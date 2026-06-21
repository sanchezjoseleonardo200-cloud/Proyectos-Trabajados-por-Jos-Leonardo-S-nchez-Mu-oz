const nombre = document.getElementById('nombre');
console.log(nombre); // muestra el elemento <input>
// Por id
const nombre = document.querySelector('#nombre');
// Por clase
const boton = document.querySelector('.btn-principal');
// Por atributo
const generoSel = document.querySelector('input[name="genero"]:checked');

// 1. Seleccionamos el formulario
const formulario = document.getElementById('formInscripcion');
// 2. Escuchamos el evento submit
formulario.addEventListener('submit', (evento) => {
 // 3. Detenemos el comportamiento por defecto del navegador
 evento.preventDefault();
 // 4. A partir de aquí, podemos leer los datos
 console.log('Formulario enviado');
});