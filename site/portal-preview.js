(() => {
  const rooms = {
    crypto: {
      title: 'Крипта MARCOSA',
      copy: 'Цифровые активы и кошелёк — отдельное пространство MARCOSA.'
    },
    protocol: {
      title: 'MNP Protocol',
      copy: 'Протокольный слой для защищённого взаимодействия между платформами и сделками.'
    },
    pay: {
      title: 'MARCOSA Pay',
      copy: 'Платёжное направление MARCOSA для денежных операций и расчётов.'
    }
  };
  const dialog = document.querySelector('#portal-dialog');
  const title = document.querySelector('#portal-dialog-title');
  const copy = document.querySelector('#portal-dialog-copy');
  if (!dialog || !title || !copy) return;

  document.querySelectorAll('[data-portal-room]').forEach((control) => {
    control.addEventListener('click', () => {
      const room = rooms[control.dataset.portalRoom];
      if (!room) return;
      title.textContent = room.title;
      copy.textContent = room.copy;
      dialog.showModal();
    });
  });

  dialog.querySelectorAll('[data-dialog-close]').forEach((control) => {
    control.addEventListener('click', () => dialog.close());
  });
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
})();
