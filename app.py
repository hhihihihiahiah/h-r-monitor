from flask import Flask, render_template_string
import feedparser
from datetime import datetime

app = Flask(__name__)

# Hírek forrásai
FEEDS = {
    'Telex': 'https://telex.hu/rss',
    '444': 'https://444.hu/feed',
    'HVG': 'https://hvg.hu/rss'
}

def get_news():
    all_news = []
    for source, url in FEEDS.items():
        feed = feedparser.parse(url)
        for entry in feed.entries:
            published = entry.get('published_parsed', None)
            timestamp = datetime(*published[:6]) if published else datetime.now()
            all_news.append({
                'source': source,
                'title': entry.title,
                'link': entry.link,
                'date': timestamp
            })
    return sorted(all_news, key=lambda x: x['date'], reverse=True)

@app.route('/')
def index():
    news_items = get_news()
    html_template = """
    <!DOCTYPE html>
    <html lang="hu">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Hírek</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { background-color: #121212; color: white; }
            .news-card { margin-bottom: 10px; background: #1e1e1e; border: none; transition: 0.3s; }
            .news-card:hover { background: #2a2a2a; }
            a { text-decoration: none; color: #00d4ff; }
            .Telex { border-left: 5px solid #00ced1; }
            .444 { border-left: 5px solid #ffff00; }
            .HVG { border-left: 5px solid #e30613; }
        </style>
    </head>
    <body class="container py-4">
        <h2 class="mb-4 text-center">Friss Hírek</h2>
        <div class="list-group">
            {% for item in news %}
            <a href="{{ item.link }}" target="_blank" class="list-group-item list-group-item-action news-card {{ item.source }}">
                <div class="d-flex w-100 justify-content-between">
                    <h6 class="mb-1 text-white">{{ item.title }}</h6>
                    <small class="text-muted">{{ item.date.strftime('%H:%M') }}</small>
                </div>
                <span class="badge bg-dark text-info">{{ item.source }}</span>
            </a>
            {% endfor %}
        </div>
    </body>
    </html>
    """
    return render_template_string(html_template, news=news_items)

if __name__ == '__main__':
    # Repliten fontos, hogy a 0.0.0.0 hoston fusson
    app.run(host='0.0.0.0', port=8080)