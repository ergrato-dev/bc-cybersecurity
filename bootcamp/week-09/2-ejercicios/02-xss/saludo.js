// Saluda con el nombre que viene después de # en la dirección.
const name = decodeURIComponent(location.hash.slice(1));
// Paso 4: esta línea interpreta el nombre como HTML.
document.getElementById("saludo").innerHTML = name ? "Hola, " + name : "";
