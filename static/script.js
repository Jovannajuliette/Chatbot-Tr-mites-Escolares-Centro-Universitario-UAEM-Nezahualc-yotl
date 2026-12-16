
const chatbox = document.getElementById("chatbox");

const input = document.getElementById("mensaje");

const formulario = document.getElementById("formChat");


/* ==========================================
   AGREGAR MENSAJE
========================================== */

function agregarMensaje(texto, tipo) {

    const mensaje = document.createElement("div");

    mensaje.classList.add("mensaje", tipo);


    if (tipo === "bot") {

        mensaje.innerHTML = `

            <div class="avatar-bot">
                🤖
            </div>

            <div class="burbuja">
                ${formatearTexto(texto)}
            </div>

        `;

    } else {

        mensaje.innerHTML = `

            <div class="burbuja">
                ${formatearTexto(texto)}
            </div>

        `;

    }


    chatbox.appendChild(mensaje);


    chatbox.scrollTo({

        top: chatbox.scrollHeight,

        behavior: "smooth"

    });

}


/* ==========================================
   FORMATEAR TEXTO
========================================== */

function formatearTexto(texto) {

    return texto
        .replace(/\n/g, "<br>")
        .replace(/•/g, "<br>•");

}


/* ==========================================
   ENVIAR MENSAJE
========================================== */

async function enviarMensaje() {

    const mensaje = input.value.trim();


    if (mensaje === "") {

        return;

    }


    agregarMensaje(mensaje, "usuario");


    input.value = "";


    try {

        // INICIO DE LA MEDICIÓN
        const tiempoInicio = performance.now();


        const respuesta = await fetch("/chatbot", {

            method: "POST",

            headers: {

                "Content-Type":
                    "application/json"

            },

            body: JSON.stringify({

                mensaje: mensaje

            })

        });


        const datos = await respuesta.json();


        // FIN DE LA MEDICIÓN
        const tiempoFin = performance.now();


        // CÁLCULO DEL TIEMPO TRANSCURRIDO
        const tiempoRespuesta = tiempoFin - tiempoInicio;


        console.log(
            "Tiempo de respuesta:",
            tiempoRespuesta.toFixed(2),
            "milisegundos"
        );


        if (!respuesta.ok) {

            agregarMensaje(
                datos.respuesta ||
                "Ocurrió un error.",
                "bot"
            );

            return;

        }


        agregarMensaje(
            datos.respuesta,
            "bot"
        );


    } catch (error) {

        console.error(error);


        agregarMensaje(

            "No fue posible conectar con el servidor. " +
            "Verifica que Flask esté ejecutándose.",

            "bot"

        );

    }

}


/* ==========================================
   SUGERENCIAS
========================================== */

function enviarSugerencia(texto) {

    input.value = texto;

    enviarMensaje();

}


/* ==========================================
   NUEVA CONVERSACIÓN
========================================== */

function nuevaConversacion() {

    chatbox.innerHTML = `

        <div class="mensaje bot">

            <div class="avatar-bot">
                🤖
            </div>

            <div class="burbuja">

                <strong>
                    Nueva conversación
                </strong>

                <p>
                    ¿En qué trámite necesitas orientación?
                </p>

            </div>

        </div>

    `;

    input.focus();

}


/* ==========================================
   FORMULARIO
========================================== */

formulario.addEventListener(
    "submit",
    function(event) {

        event.preventDefault();

        enviarMensaje();

    }
);


/* ==========================================
   ENTER
========================================== */

input.addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {

            event.preventDefault();

            enviarMensaje();

        }

    }
);
