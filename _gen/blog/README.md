# Blog de gavamar.si

Las entradas son archivos JSON en `_gen/blog/posts/`, con nombre `AAAA-MM-DD-slug.json`:

```json
{"date":"2027-01-08","slug":"mi-entrada","cat":"Playa","title":"Título",
 "lead":"Entradilla de una o dos frases.","img":"archivo.webp",
 "alt":"Descripción de la foto","body":"<p>HTML del texto, con <h2> para subtítulos.</p>"}
```

- `img` es un archivo de `_gen/img/` (fotos reales de Gavà o Gavà Mar, con su crédito en la página de créditos, que está en `_gen/build.py`).
- Categorías usadas: Historia, Naturaleza, Playa, Planes, Moverse, Agenda, Gastronomía, Vivir aquí.
- Solo datos comprobados, con la fuente al final si es una noticia o un evento.

Para regenerar toda la web (blog, portada con las 3 últimas entradas, sitemap):

```
python3 -I _gen/build.py
```

El script construye la web en una carpeta temporal y la copia a la raíz del repo, sin tocar `.git`, `_gen` ni `README.md`. Después: commit, push a `main` y deploy en Hostinger (`hosting_git_deploy-website-repository`, dominio gavamar.si, rama main, directory vacío).
