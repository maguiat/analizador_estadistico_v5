function actualizarIntervaloDiscreta() {
  const tipo = document.querySelector('input[name="tipo"]:checked');
  const campoB = document.getElementById('campo_b_discreta');
  if (!campoB) return;
  if (tipo && tipo.value === 'entre') {
    campoB.disabled = false;
  } else {
    campoB.disabled = true;
    // Si querés además borrar el valor cuando no es intervalo, descomentá:
    // campoB.value = '';
  }
}

function actualizarIntervaloParam() {
  const tipo = document.querySelector('input[name="tipo_prob"]:checked');
  const campoB = document.getElementById('campo_b_param');
  if (!campoB) return;
  if (tipo && tipo.value === 'entre') {
    campoB.disabled = false;
  } else {
    campoB.disabled = true;
    // Si querés además borrar el valor cuando no es intervalo, descomentá:
    // campoB.value = '';
  }
}

function actualizarModoParam() {
  const modo = document.querySelector('input[name="modo"]:checked');
  const bloqueProb = document.getElementById('bloque_prob');
  const bloqueCrit = document.getElementById('bloque_critico');
  if (!bloqueProb || !bloqueCrit) return;

  if (modo && modo.value === 'prob') {
    bloqueProb.style.display = '';
    bloqueCrit.style.display = 'none';
  } else if (modo && modo.value === 'critico') {
    bloqueProb.style.display = 'none';
    bloqueCrit.style.display = '';
  }
}

document.addEventListener('DOMContentLoaded', () => {
  // Discreta: b solo cuando es intervalo
  document.querySelectorAll('input[name="tipo"]').forEach(r => {
    r.addEventListener('change', actualizarIntervaloDiscreta);
  });
  actualizarIntervaloDiscreta();

  // Parámetros: b solo cuando es intervalo
  document.querySelectorAll('input[name="tipo_prob"]').forEach(r => {
    r.addEventListener('change', actualizarIntervaloParam);
  });
  actualizarIntervaloParam();

  // Mostrar solo probabilidad o solo valor crítico
  document.querySelectorAll('input[name="modo"]').forEach(r => {
    r.addEventListener('change', actualizarModoParam);
  });
  actualizarModoParam();
});

function borrarDiscreta() {
  const names = ["xs", "ps", "sigma", "n", "a", "b"];
  names.forEach((name) => {
    const el = document.getElementsByName(name)[0];
    if (el) el.value = "";
  });
  // Por si quedaba b deshabilitado/extraño
  actualizarIntervaloDiscreta();
}

function borrarParam() {
  const names = ["mu", "sigma", "n", "a", "b", "p"];
  names.forEach((name) => {
    const el = document.getElementsByName(name)[0];
    if (el) el.value = "";
  });
  actualizarIntervaloParam();
  actualizarModoParam();
}

