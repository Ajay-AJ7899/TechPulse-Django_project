# TechPulse · AI tool directory and tech news

TechPulse is a Django web app for finding AI tools and reading news about them. Search for a company, narrow the results by category, then open a tool to see related articles and alternatives in the same category.

**Python 3.12 · Django 6.0 · SQLite · Django templates · CSS**

[Run locally](#run-locally) · [Try the demo](#try-the-demo) · [How it works](#how-it-works)

## Features

- **Search and filter** by tool name, company or description. Combine a search with a category or the trending filter.
- **Explore a tool** with its rating, website, up to five related articles and up to four similar tools.
- **Browse news** by publication date, search article titles or filter by a specific tool.
- **Manage content** through Django admin. Editors can add tools, flag trending entries and link one article to several tools.

The directory uses stored records. Ratings and trending flags are curated, and the included news articles are sample content. No external AI API key is needed.

## Run locally

Install Git and Python 3.12. Clone the repository into a folder named `techpulse`.

```bash
git clone https://github.com/Ajay-AJ7899/django---ai-tools-.git techpulse
cd techpulse
```

Create a fresh virtual environment. Use the block for your operating system.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install Django and prepare the local database.

```bash
python -m pip install "Django>=6.0,<6.1"
python manage.py migrate
python manage.py runserver
```

Open [localhost:8000](http://127.0.0.1:8000/). If the directory is empty, stop the server with Ctrl+C and run the following commands. A fresh database gets **6 categories, 10 tools and 12 articles**.

```bash
python manage.py seed_data
python manage.py runserver
```

## Try the demo

With the server running and sample data loaded, follow these links in order.

| Step | Local page | What to look for |
| --- | --- | --- |
| 1 | [Search for OpenAI](http://127.0.0.1:8000/?q=openai) | Matches across tool names, companies and descriptions |
| 2 | [Open ChatGPT](http://127.0.0.1:8000/tools/chatgpt/) | Related news and other chatbots |
| 3 | [Browse ChatGPT news](http://127.0.0.1:8000/news/?tool=chatgpt) | Articles linked to this tool |
| 4 | [Explore trending tools](http://127.0.0.1:8000/?trending=1) | Entries marked as trending by an editor |

To edit content, run `python manage.py createsuperuser` in a second terminal with the same environment active. Sign in at [Django admin](http://127.0.0.1:8000/admin/), create a category, add a tool and select it under **Related tools** on an article. Reopen the tool page to see the connection.

## How it works

A category contains many tools. Each tool belongs to one category, while a news article can reference several tools and each tool can appear in several articles.

| Component | Responsibility |
| --- | --- |
| [aitools](aitools/) | Categories, tool profiles, search, filters and similar tools |
| [technews](technews/) | Article lists, article details and links between news and tools |
| [techpulse](techpulse/) | Project settings, SQLite configuration and top-level routing |
| [templates](templates/) and [static](static/) | Shared page layout and styles |

The [tool views](aitools/views.py) combine Django `Q` expressions for case-insensitive search and use `select_related("category")` to load each tool with its category. The [news views](technews/views.py) use `prefetch_related("related_tools")` to fetch linked tools in batches.

## Development notes

- **Adding tools** — Use Django admin. In [aitools/urls.py](aitools/urls.py), the detail route currently matches `/tools/add/` and `/tools/cbv/` before their dedicated views. Move both fixed paths above `tools/<slug:slug>/` to resolve the conflict. Apply the same ordering to `cbv/` in [technews/urls.py](technews/urls.py).
- **Deployment** — The checked-in settings are for local development. Before publishing a live instance, configure a fresh secret key outside source control, disable debug mode and restrict allowed hosts.

