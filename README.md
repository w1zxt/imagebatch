# imagebatch

Resize and convert images in batches.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py input_images output_images --width 800 --format webp
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Пакетное изменение размера и формата изображений. Установка и запуск — команды выше. Демонстрационный проект с открытым кодом.

## Limitations / Ограничения
Processes local images; same-name outputs are never overwritten. / Локальная обработка без перезаписи.

[Portfolio](https://w1zxt.github.io/)
