# DJ

Teaching repo: Django + Django REST framework demos, NLP supervised-learning projects, and an Instagram feed scraper. Built while learning the Django stack.

## Features

- REST framework demos (`rest/`, `rest2/`)
- Standalone Django demos (`demo/`)
- NLP supervised-learning project (flow diagram + notes)
- Instagram feed scraper notebook
- 158 KB of teaching notes in `django_teaching_docs.txt`
- Curriculum tracker in `Djang_syllabus_status.txt`

## Tech Stack

| Layer | Choice |
|-------|--------|
| Framework | Django, Django REST framework |
| Language | Python |
| ML / NLP | scikit-learn, NLTK (typical pairing for these projects) |
| Notebook | Jupyter / IPython |

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install django djangorestframework scikit-learn nltk jupyter
jupyter notebook Instagram.ipynb
# or, for the REST demos:
cd rest && python manage.py migrate && python manage.py runserver
```

Each REST app is its own project — run `manage.py` from inside it.

## Project Structure

```
.
├── .ipynb_checkpoints/                       # Notebook autosaves
├── demo/                                     # Standalone Django demos
├── rest/                                     # REST framework demo #1
├── rest2/                                    # REST framework demo #2
├── Instagram.ipynb                           # Instagram feed scraper
├── Djang_syllabus_status.txt                 # Curriculum tracker
├── django_teaching_docs.txt                  # Teaching notes
└── Django_NLP_Supervised_learning_project_flow.png
```

## Configuration

None bundled. Each `rest*/` and `demo/` carries its own `settings.py` and may need a `DATABASE_URL` or local SQLite path.

## Deployment

Not intended for production. Local learning only — paste into a venv and run the notebooks.

## License

MIT
