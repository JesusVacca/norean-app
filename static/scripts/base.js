window.addEventListener('DOMContentLoaded', function () {
    const $ = (selector) => document.querySelector(selector);
    const $$ = (selector) => document.querySelectorAll(selector);

    const sidebar = $('#sidebar');
    const toggleButton = $('#sidebar-button');
    const dropdownItems = $$('.menu-item-dropdowm');
    const allLinks = $$('.menu__link');

    const toasts = $('div.toasts');

    if(toasts){
    let timer = 5000;
      toasts.querySelectorAll('.toast').forEach((toast, i)=>{
        const delay = i * .4;
        timer += delay * 500;
        setTimeout(()=>{
          toast.classList.add('show')
          toast.style.setProperty('--delay',`${delay}s`);
        },delay * 500)
      })
      setTimeout(()=>{
        toasts.querySelectorAll('.toast').forEach((toast, i)=>{
          toast.style.opacity = '0.8';
        })
      },timer)
    }



    // ───────────────────────────────────────
    // 👉 Restaurar estado guardado (menú activo y submenú abierto)
    const savedIndex = localStorage.getItem('activeMenuIndex');
    if (savedIndex !== null) {
        const savedLink = allLinks[savedIndex];
        if (savedLink) {
            savedLink.classList.add('active');
            // Si está en un submenú, abrirlo también
            const parentDropdown = savedLink.closest('.menu-item-dropdowm');
            if (parentDropdown) {
                parentDropdown.classList.add('menu-item-toggle');
                const subMenu = parentDropdown.querySelector('.sub__menu');
                subMenu.style.height = subMenu.scrollHeight + 'px';
                const dropdownLink = parentDropdown.querySelector('.menu__link');
                dropdownLink?.setAttribute('aria-expanded', 'true');
            }
        }
    }
    const sidebarClosed = localStorage.getItem('sidebarClosed') === 'true';
    if (sidebarClosed) {
        sidebar.classList.add('toggle');
    }

    // ───────────────────────────────────────
    // 👉 Alternar visibilidad del sidebar
    toggleButton.addEventListener('click', () => {
        sidebar.classList.toggle('toggle');
        localStorage.setItem('sidebarClosed', sidebar.classList.contains('toggle'));
    });

    // ───────────────────────────────────────
    // 👉 Manejar submenús desplegables
    dropdownItems.forEach((menuItem) => {
        const link = menuItem.querySelector('.menu__link');
        const subMenu = menuItem.querySelector('.sub__menu');

        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');

            // Prevenir navegación solo si es un botón, no una ruta
            if (!href || href === '#') {
                e.preventDefault();
            }

            const isOpen = menuItem.classList.contains('menu-item-toggle');

            // Cierra todos los submenús
            dropdownItems.forEach((item) => {
                item.classList.remove('menu-item-toggle');
                item.querySelector('.sub__menu').style.height = '0';
                item.querySelector('.menu__link')?.setAttribute('aria-expanded', 'false');
            });

            // Abrir solo si no estaba abierto
            if (!isOpen) {
                menuItem.classList.add('menu-item-toggle');
                subMenu.style.height = subMenu.scrollHeight + 'px';
                link.setAttribute('aria-expanded', 'true');
            }
        });
    });

    // ───────────────────────────────────────
    // 👉 Activar enlace y guardar en localStorage
    allLinks.forEach((link, index) => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');
            // Solo prevenir si es un botón sin navegación
            if (!href || href === '#') {
                e.preventDefault();
            }

            // Activar el enlace visualmente
            allLinks.forEach((l) => l.classList.remove('active'));
            link.classList.add('active');

            // Guardar el índice en localStorage
            localStorage.setItem('activeMenuIndex', index);
        });
    });
});
