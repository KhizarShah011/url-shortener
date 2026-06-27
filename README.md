# URL Shortener

A lightweight **URL shortener** web service built with **Python** and **Flask**. Submit a long URL and get back a short code that redirects to the original — with basic click tracking.

## ✨ Features

- Shorten any URL into a compact code
- Redirect short codes to the original URL
- Track how many times each short link is clicked
- Clean JSON API

## 🛠️ Built With

- Python 3
- Flask

## 🚀 Getting Started

```bash
git clone https://github.com/KhizarShah011/url-shortener.git
cd url-shortener
pip install -r requirements.txt
python app.py
```

The app runs at `http://localhost:5000`.

## 📚 API Endpoints

| Method | Endpoint        | Description                          |
| ------ | --------------- | ------------------------------------ |
| POST   | `/shorten`      | Shorten a URL (JSON: `{"url": ...}`) |
| GET    | `/<code>`       | Redirect to the original URL         |
| GET    | `/stats/<code>` | View click stats for a short code    |

### Example

```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/KhizarShah011"}'
```

## 🗺️ Roadmap

- [ ] Persist links in a database
- [ ] Add a simple web UI
- [ ] Custom short codes

## 📫 Contact

- Email: imkhizarshah11@gmail.com
- GitHub: [@KhizarShah011](https://github.com/KhizarShah011)

---

> Built and maintained by Khizar Shah.
