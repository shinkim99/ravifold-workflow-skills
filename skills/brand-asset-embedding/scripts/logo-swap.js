/* logo-swap.js -- 라이트/다크 로고 이미지 2벌 전환 로직.
   SVG가 없어 currentColor 방식(logo-inline.html)을 못 쓸 때 쓴다.

   축3(design-theme-auth)의 theme-init.js/theme-toggle.js가 <html>의
   data-theme 속성을 바꾸는 것을 MutationObserver로 감시해서 <img>의
   src만 교체한다 -- data-theme 속성 자체는 건드리지 않는다(축3의
   역할을 침범하지 않는다).

   바꿀 곳: LOGO_IMG_SELECTOR, LIGHT_SRC, DARK_SRC */
(function () {
  var LOGO_IMG_SELECTOR = "#brand-logo"; // 실제 <img> id/class로 바꿀 것
  var LIGHT_SRC = "logo-light.png"; // 라이트 테마용 로고 경로로 바꿀 것
  var DARK_SRC = "logo-dark.png"; // 다크 테마용 로고 경로로 바꿀 것

  function applyLogo(img) {
    var theme = document.documentElement.getAttribute("data-theme");
    img.src = theme === "dark" ? DARK_SRC : LIGHT_SRC;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var img = document.querySelector(LOGO_IMG_SELECTOR);
    if (!img) return;
    applyLogo(img); // 최초 진입 시 현재 테마에 맞게 1회 적용

    // <html data-theme="..."> 속성 변경을 감시한다 -- theme-toggle.js가
    // 이 속성을 바꿀 때마다 로고도 같이 전환된다.
    var observer = new MutationObserver(function (mutations) {
      for (var i = 0; i < mutations.length; i++) {
        if (mutations[i].attributeName === "data-theme") {
          applyLogo(img);
          break;
        }
      }
    });
    observer.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  });
})();
