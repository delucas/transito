# Examen de manejo – La Matanza

Colección de preguntas multiple choice del examen teórico de manejo de La Matanza,
para que las personas mayores puedan repasar.

## Objetivo

1. `preguntas.md`: fuente única de verdad con todas las preguntas.
2. Un documento imprimible **sin respuestas** (para practicar).
3. Una hoja de **respuestas** aparte (referencia de la opción correcta).
4. `index.html`: simulador web (Vue + Bootstrap por CDN, sin estilos propios) que
   lee `preguntas.md` en vivo. Se publica en GitHub Pages (`.nojekyll`); local con `make serve`.

## Formato de `preguntas.md`

```
## 12. ¿Qué indica una luz amarilla intermitente?
- a) Detenerse siempre
- [x] b) Precaución, se puede avanzar con cuidado
- c) Acelerar para cruzar
```

- `[x]` = opción correcta confirmada.
- `[-]` = opción descartada (se sabe que NO es correcta, pero no cuál sí).
- Sin marca = desconocida.
- Si no hay `[x]`, la pregunta queda "sin respuesta confirmada"; en la hoja de
  respuestas se indica "?" y las descartadas.
- Si la pregunta trae imagen, se recorta solo la parte necesaria a
  `img/NN.png` o `.jpeg` (NN = número de pregunta) y se referencia debajo del título con
  `![descripción](img/NN.png)`.
- Numeración correlativa; no reordenar para que las referencias no cambien.

## Cómo ingresan las preguntas

- El usuario las pasa de a una por el chat, o pega varias en `entrada.txt` (formato libre).
- El agente las normaliza al formato de arriba, las agrega al final de
  `preguntas.md` y vacía `entrada.txt` al terminar.
- Repetidas: antes de agregar, buscar en `preguntas.md` si ya existe (mismo
  enunciado aunque cambie la redacción o el orden de opciones). Si existe, NO
  agregarla; avisar "ya está como la Nº X" y, si la respuesta marcada difiere,
  señalar la discrepancia.
- Marcas aceptadas al ingresar: `*`, `(ok)`, `✓`, "correcta: b", etc. para la
  correcta; `x`, `(no)`, "no es la c" para las descartadas. Ante la duda, preguntar.
- No inventar respuestas: si no está marcada, no se asume. El agente puede
  sugerir la que cree correcta (citando la norma si la sabe) y la marca solo
  si el usuario confirma.

## Salida imprimible

Mientras se cargan preguntas, solo se actualiza `preguntas.md`. Los HTML se
regeneran cuando el usuario lo pida, con `python3 imprimible/generar.py` (lee `preguntas.md`,
escribe en `imprimible/` `examen.html`, `examen_resuelto.html` y `respuestas.html`, y valida que no falten preguntas ni
imágenes).

- **Nunca cortar una pregunta entre páginas**: cada pregunta (enunciado +
  imagen + opciones) y cada fila de respuestas lleva `break-inside: avoid`.
  Verificar imprimiendo a PDF (Chrome headless `--print-to-pdf`) y mirando
  las páginas.

Generar en español, A4, fuente grande y legible (lector mayor):
- `examen.html` → preguntas con opciones y casilla para marcar, sin respuestas.
- `examen_resuelto.html` → igual a `examen.html` pero con la opción correcta
  marcada (☒ y en negrita).
- `respuestas.html` → número de pregunta + letra correcta (o "?" + descartadas).
Imprimir desde el navegador (Ctrl+P → guardar como PDF o imprimir).
