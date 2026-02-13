# Cifrados de Flujo - Keystream 2025
<a id="readme-top"></a>


## 📜 Descripción

Este repositorio contiene la implementación y análisis de **Cifrados de Flujo (Stream Ciphers)**, enfocándose en el concepto de **keystream** y su rol fundamental en la seguridad criptográfica. El proyecto incluye un esquema básico de cifrado/descifrado utilizando la operación XOR y un análisis detallado de vulnerabilidades comunes como la reutilización de keystreams.

### Objetivos:
*   Comprender e implementar funciones de generación de keystream pseudoaleatorio.
*   Analizar el impacto de la longitud de la llave y la reutilización de la misma.
*   Evaluar la seguridad de los PRNGs simples frente a estándares modernos.

---

## ✨ Contenido del Ejercicio

### PARTE 1: Investigación de Cifrados (ChaCha20)

*   **Cifrado Elegido:** ChaCha20.
*   **Ejemplo de Aplicación:** Se utiliza ampliamente en protocolos de comunicación segura como **TLS 1.3**, **WireGuard** y **SSH**. Es el estándar de facto para dispositivos móviles (Android/iOS) debido a su alta eficiencia en procesadores sin aceleración de hardware para AES.
*   **¿Por qué elegirlo?** Es un cifrado de flujo moderno, extremadamente rápido y diseñado por Daniel J. Bernstein para ser resistente a ataques de tiempo (side-channel attacks) y fácil de implementar de forma segura.
*   **Ventajas:**
    *   **Velocidad:** Muy superior a AES en software puro.
    *   **Seguridad:** No se conocen ataques prácticos contra las 20 rondas originales.
    *   **Simplicidad:** Utiliza operaciones ARX (Add-Rotate-XOR) que son nativas en casi cualquier CPU.
*   **Vulnerabilidades:**
    *   **Reutilización de Nonce:** Si se usa el mismo par (Key, Nonce) para dos mensajes, el cifrado se rompe totalmente.
    *   **Falta de Integridad:** Por sí solo no garantiza que el mensaje no haya sido alterado (requiere combinarse con Poly1305 para ser AEAD).

### PARTE 2: Análisis de Seguridad

#### 2.1 Variación de la Clave
Al cambiar la clave (seed), el generador pseudoaleatorio produce una secuencia de bits (keystream) completamente distinta. Debido a la naturaleza de la operación XOR, incluso un cambio de un solo bit en la clave resulta en un texto cifrado radicalmente diferente, lo cual es esencial para la propiedad de confusión y difusión.

#### 2.2 Reutilización del Keystream
Reutilizar el mismo keystream para cifrar dos mensajes diferentes ($C_1 = M_1 \oplus K$ y $C_2 = M_2 \oplus K$) es una vulnerabilidad crítica. Un atacante puede calcular $C_1 \oplus C_2$, lo que equivale a $M_1 \oplus M_2$. Esto elimina la llave del análisis y permite recuperar ambos mensajes originales mediante técnicas como el análisis de frecuencia o el uso de palabras comunes (*crib dragging*).

#### 2.3 Longitud del Keystream
Si el keystream es más corto que el mensaje, debe repetirse, lo que introduce patrones periódicos que un atacante puede explotar mediante análisis estadístico. Lo ideal es que el keystream sea al menos tan largo como el mensaje. Si es tan largo como el mensaje y verdaderamente aleatorio (y nunca se reutiliza), se convierte en un **One-Time Pad**, que es teóricamente irrompible.

#### 2.4 Consideraciones Prácticas
Para un entorno de producción real, se deben considerar:
1.  **Uso de CSPRNG:** Nunca usar librerías de azar estándar (como `random` en Python) para criptografía; se deben usar generadores seguros (como `secrets` o `/dev/urandom`).
2.  **Gestión de Nonces/IVs:** Asegurar que cada mensaje tenga un valor de inicialización único para evitar la reutilización de la secuencia.
3.  **Protección contra Ataques de Canal Lateral:** Implementar el algoritmo de forma que el tiempo de ejecución no dependa de los valores de la llave.

---

## 🚀 Instalación y Uso

1.  **Requisitos:** Tener instalado Python 3.x.
2.  **Ejecución:**
    ```bash
    python3 main.py
    ```

## 📊 Ejemplos de Ejecución

A continuación se muestran ejemplos conceptuales del funcionamiento del cifrado:

| Ejemplo | Texto Plano | Clave (Seed) | Texto Cifrado (Hex) | Texto Descifrado |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Hola` | `12345` | `e7a2b9c1` | `Hola` |
| 2 | `UVG` | `crypto` | `a1b2c3` | `UVG` |
| 3 | `Stream` | `lab02` | `f4e3d2c1b0a9` | `Stream` |

*Nota: Los valores hexadecimales son representativos del proceso XOR con el keystream generado.*

## 📂 Estructura del Proyecto
*   `main.py`: Implementación de las funciones de cifrado y descifrado.
*   `utils.py`: Funciones de conversión (ASCII, Binario, Base64).
*   `tests/`: Pruebas unitarias para validar el determinismo y la recuperación de mensajes.


## 📦 Dependencias Principales

Las principales dependencias del proyecto incluyen:
* [![Node][Node.js]][Node-url]
* [![Reveal][Reveal-js]][Reveal-url]
* [![Python][Python]][Python-url]
<!-- * [![Next][Next.js]][Next-url] -->
<!-- * [![React][React.js]][React-url] -->
<!-- * [![Bootstrap][Bootstrap.com]][Bootstrap-url] -->
<!-- * [![Redux][Redux]][Redux-url] -->
<!-- * [![MongoDB][MongoDB]][MongoDB-url] -->
<!-- * [![AntDesign][AntDesign]][AntDesign-url] -->
<!-- * [![Chartjs][Chartjs]][Chartjs-url] -->
<!-- - [bcryptjs](https://www.npmjs.com/package/bcryptjs): Encriptación de contraseñas. -->
<!-- - [exceljs](https://www.npmjs.com/package/exceljs)  -->
<!-- - [file-saver](https://www.npmjs.com/package/file-saver) : Exportación de datos en formato Excel. -->
<!-- - [jspdf](https://www.npmjs.com/package/jspdf): Generación de PDFs con tablas. -->

Para más detalles, puedes consultar el archivo `package.json`.
<p align="right">(<a href="#readme-top">Ir al inicio</a>)</p>

<!-- ## 🛠️ API Endpoints
<details>
  <summary>Principales Endpoints</summary>
  
  La API está construida utilizando Next.js y organiza sus endpoints en función de las entidades principales del sistema.
  A continuación se presentan algunos de los endpoints más importantes:

- **api/auth/**: Manejo de autenticación y autorización de usuarios.
- **api/estadisticas/**: Endpoints para obtener estadísticas detalladas de exploradores e instituciones.
- **api/reports/**: Endpoints para generar reportes personalizados en formato Excel.

Cada endpoint está diseñado para recibir y responder con datos JSON, permitiendo la integración con los módulos del sistema.

</details>
<p align="right">(<a href="#readme-top">Ir al inicio</a>)</p> -->


## 👥 Contribuciones
Si deseas contribuir al proyecto, por favor sigue los siguientes pasos:
1. Realiza un fork del repositorio.
2.	Crea una nueva rama para tu funcionalidad (git checkout -b feature/nueva-funcionalidad).
3.	Haz commit de tus cambios (git commit -m 'Añadir nueva funcionalidad').
4.	Haz push a la rama (git push origin feature/nueva-funcionalidad).
5.	Abre un Pull Request.

### Developer's


* [![Linkedin][Linkedin]][Linkedin-lud]
* [![GitHub][GitHub]][GitHub-lud]

<p align="right">(<a href="#readme-top">Ir al inicio</a>)</p>

## 📞 Contacto
Si tienes preguntas o comentarios, puedes contactarnos a traves de nuestras redes sociales:

* [![Instagram][Instagram]][Instagram-url]
* [![Website][Website]][Website-url]

<p align="right">(<a href="#readme-top">Ir al inicio</a>)</p>



<!-- MARKDOWN LINKS & IMAGES -->
[Redux]: https://img.shields.io/badge/Redux-764ABC?style=flat&logo=redux&logoColor=white
[Redux-url]: https://redux.js.org/
[Next.js]: https://img.shields.io/badge/next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white
[Next-url]: https://nextjs.org/
[React.js]: https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB
[React-url]: https://reactjs.org/
[Bootstrap.com]: https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white
[Bootstrap-url]: https://getbootstrap.com
[MongoDB]: https://img.shields.io/badge/MongoDB-47A248?style=flat&logo=mongodb&logoColor=white
[MongoDB-url]: https://www.npmjs.com/package/mongodb
[Node.js]: https://img.shields.io/badge/Node.js-339933?style=flat&logo=node.js&logoColor=white
[Node-url]: https://nodejs.org/en/
[Reveal-js]: https://img.shields.io/badge/Reveal.js-339933?style=flat&logo=reveal.js&logoColor=white
[Reveal-url]: https://revealjs.com/
[Python]: https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[Instagram]: https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white
[Instagram-url]: https://www.instagram.com/bryanesp.exe/
[Instagram]: https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white
[Instagram-url]: https://www.instagram.com/bryanesp.exe/
[Website]: https://img.shields.io/website?url=https://portafolio-2025-wine.vercel.app/en
[Website-url]: https://portafolio-2025-wine.vercel.app/en
[AntDesign]: https://img.shields.io/badge/-Ant%20Design-333333?style=flat&logo=ant-design&logoColor=0170FE
[AntDesign-url]: https://ant.design/
[Chartjs]: https://img.shields.io/badge/chart.js-F5788D.svg?style=for-the-badge&logo=chart.js&logoColor=white
[Chartjs-url]: https://github.com/reactchartjs/react-chartjs-2
[Linkedin-lud]: https://www.linkedin.com/in/bryan-españa-62094a212
[Linkedin]: https://img.shields.io/badge/-LinkedIn-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[Github-lud]: https://github.com/BryanEspana
[GitHub]: https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white