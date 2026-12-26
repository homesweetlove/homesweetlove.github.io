"""Run from the repository root with Chrome, playwright and pypdf installed."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright
from pypdf import PdfReader


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check(browser, url, width, locale, scheme):
    context = browser.new_context(
        locale=locale, color_scheme=scheme, reduced_motion="reduce",
        viewport={"width": width, "height": 890},
    )
    # Keep the test local, including when a page references remote fonts.
    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(url) else r.abort())
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
    for name in ("index", "work", "resume", "cv", "torchclinic"):
        page.goto(f"{url}{name}.html")
        page.evaluate("document.fonts.ready")
        assert "TorchClinic" in page.locator("body").inner_text()
        overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if overflow > 1:
            errors.append(f"{name} at {width}px overflows by {overflow}px")
        if name in ("index", "work"):
            assert page.locator("html").get_attribute("lang") == locale[:2]
            selector = ".study-list" if name == "index" else "#torchclinic"
            page.locator(selector).screenshot(path=f"previews/{name}-{width}.png")
        if name == "index":
            page.locator(".study-list a").first.click()
            page.wait_for_url("**/work.html#torchclinic")
            assert page.locator("#torchclinic").is_visible()
        if name == "work":
            for selector, count, index, expected in (
                ("#ramflow-linux", 8, 7, "86.5%"),
                ("#semg", 6, 4, "−0.007°"),
            ):
                panel = page.locator(selector + " .experiment")
                assert panel.locator("option").count() == count
                panel.locator("select").select_option(index=index)
                assert expected in panel.inner_text()
                panel.screenshot(path=f"previews/{selector[1:]}-{width}.png")
            assert page.locator(".travel-screens img").count() == 3
            for img in page.locator(".travel-screens img").all():
                img.scroll_into_view_if_needed()
                img.evaluate("img => img.decode()")
                assert img.evaluate("img => img.naturalWidth === 390")
            for lang in ("en" if locale.startswith("ko") else "ko", locale[:2]):
                page.locator(".lang-toggle").click()
                page.locator(f'html[lang="{lang}"]').wait_for()
        if name == "torchclinic":
            assert "resnet18" in page.locator("h1").inner_text()
            assert page.locator("table").count() >= 3
            page.screenshot(path=f"previews/cpu-{width}.png")
        if width == 1366 and name in ("resume", "cv"):
            path = f"previews/{name}.pdf"
            page.pdf(path=path, format="A4", prefer_css_page_size=True, print_background=True)
            count = len(PdfReader(path).pages)
            print(f"{name} print pages = {count}", flush=True)
            if name == "resume" and count != 1:
                errors.append(f"Resume should fit on one page, got {count}")
    context.close()
    return errors


def main():
    Path("previews").mkdir(exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(Path.cwd())))
    Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/"
    failures = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome")
            for width, locale, scheme in [
                (390, "ko-KR", "light"), (1366, "en-US", "light"),
                (320, "en-US", "dark"), (768, "ko-KR", "dark"),
            ]:
                print(f"Checking {width}px {locale} {scheme}", flush=True)
                failures.extend(check(browser, url, width, locale, scheme))
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    if failures:
        raise AssertionError(failures)


if __name__ == "__main__":
    main()
