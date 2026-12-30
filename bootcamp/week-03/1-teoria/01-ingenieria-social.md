# 🎭 Ingeniería social

## 🎯 Objetivos

- Explicar por qué funciona la ingeniería social sin culpar a la víctima.
- Reconocer las fases y las palancas de un engaño.
- Diferenciar las variantes de phishing por canal y objetivo.

## 1. Atacar el proceso, no la máquina

La **ingeniería social** consigue que una persona haga algo que no haría si conociera la verdad: entregar una clave, aprobar un pago, abrir una puerta.

Suele presentarse como «el eslabón débil es el usuario». Es una explicación pobre. Recibimos decenas de mensajes al día, muchos urgentes y legítimos; hacer clic es parte del trabajo. Si un solo clic hunde a la organización, **falló el diseño**, no la persona. Por eso esta semana estudia tres defensas juntas: técnica, proceso y personas.

## 2. Fases de un engaño

1. **Investigación.** Redes sociales, página web, ofertas de empleo. De ahí salen nombres, cargos, proveedores y programas en uso.
2. **Pretexto.** Una historia creíble: el proveedor que cambió de cuenta, el soporte técnico, la entrega retenida.
3. **Contacto.** Correo, mensaje, llamada, código QR o visita.
4. **Acción.** La víctima entrega, paga, instala o aprueba.
5. **Aprovechamiento.** Entrar a la cuenta, moverse a otros sistemas, cobrar.

![Fases de un engaño y dónde se puede cortar](../0-assets/01-fases-del-engano.svg)

Cada fase es una oportunidad para detenerlo. Publicar menos detalles internos dificulta la primera; una segunda aprobación corta la cuarta.

## 3. Las palancas

| Palanca | Cómo suena | Pregunta que la desarma |
| --- | --- | --- |
| Autoridad | «Soy el rector, necesito esto ya» | ¿Puedo confirmarlo por otro canal? |
| Urgencia | «Se bloquea en 30 minutos» | ¿Qué pasa de verdad si espero diez? |
| Miedo | «Hay una denuncia en su contra» | ¿Así notifica esta entidad? |
| Recompensa | «Ganaste», «reembolso pendiente» | ¿Yo participé en algo? |
| Ayuda | «Soy nuevo y no puedo entrar» | ¿Cuál es el proceso normal? |
| Familiaridad | «Te lo pide Laura, de contabilidad» | ¿Laura sabe de esto? |

La señal más fiable no es la mala ortografía, que casi ha desaparecido. Es la **combinación** de tres cosas: presión, pedido fuera de lo normal y un canal que tú no elegiste.

## 4. Variantes

| Nombre | Descripción |
| --- | --- |
| Phishing | Mensajes masivos con una excusa genérica |
| Spear phishing | Dirigido a una persona, con datos reales |
| Whaling | Dirigido a directivos |
| BEC (compromiso de correo empresarial) | Suplanta a un jefe o proveedor para desviar pagos; muchas veces sin enlaces ni adjuntos |
| Smishing | Por SMS o mensajería |
| Vishing | Por llamada |
| Quishing | Con un código QR, que oculta la dirección y saca la víctima a su teléfono |
| Pretexting | Construir una identidad falsa para obtener datos |
| Tailgating | Entrar a un lugar detrás de alguien autorizado |

El BEC merece atención: **no hay nada que un antivirus detecte**. Es un correo normal que pide cambiar un número de cuenta. Solo lo detiene el proceso.

### Caso: Twitter, 2020

Llamaron a empleados haciéndose pasar por soporte interno y consiguieron acceso a herramientas administrativas. Desde ellas tomaron cuentas de figuras públicas y publicaron una estafa con criptomonedas. La entrada fue una llamada telefónica.

**Lección**: las herramientas internas poderosas necesitan autenticación resistente al phishing y aprobación de dos personas.

## 5. Límites éticos y legales

En Colombia, la Ley 1273 de 2009 tipifica, entre otros, el acceso abusivo a un sistema informático (269A), la violación de datos personales (269F) y la suplantación de sitios web para capturar datos personales (269G).

Las organizaciones hacen **simulacros** de phishing, pero con autorización escrita, alcance definido y sin humillar a quien cae. En este bootcamp **no se envían mensajes de prueba a nadie**: se analizan muestras inventadas que usan dominios `.example`, reservados para documentación.

## ✅ Comprueba que lo entendiste

1. Un correo sin enlaces ni adjuntos, ¿puede ser un ataque? Da un ejemplo.
2. Elige un mensaje sospechoso que hayas recibido. ¿Qué palancas usaba?
3. ¿Por qué castigar a quien hizo clic empeora la seguridad?

[← Semana](../README.md) · [Siguiente: Señales técnicas de un correo →](02-senales-tecnicas.md)
