from datetime import datetime, timezone
import html
import os
import random
from flask import Flask, render_template, request
from google.cloud import storage

app = Flask(__name__)
app.config.from_pyfile('config.py')

PONGAL_WISHES = [
    (
        'May the sweetness of overflowing milk and jaggery fill your life with'
        ' endless joy, prosperity, and good health. Happy Pongal!'
    ),
    (
        'Wishing you a bountiful harvest of happiness, peace, and success this'
        ' festive season. Pongalo Pongal!'
    ),
    (
        'May the warmth of the harvest sun bring bright new beginnings and'
        ' abundance to your home. Happy Pongal!'
    ),
    (
        'As the new rice boils over with sweetness, may your days overflow'
        ' with love, laughter, and prosperity. Happy Pongal!'
    ),
]


def save_greeting_to_gcs(name: str, wish: str) -> None:
    """Saves the generated greeting to the GCS bucket configured in config.py."""
    bucket_name = app.config.get('CLOUD_STORAGE_BUCKET')
    if not bucket_name or bucket_name == '[YOUR-BUCKET-NAME]':
        return

    project_id = app.config.get('PROJECT_ID')
    client = (
        storage.Client(project=project_id)
        if project_id and project_id != '[YOUR-PROJECT-ID]'
        else storage.Client()
    )
    bucket = client.bucket(bucket_name)

    timestamp = datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')
    blob = bucket.blob(f'greetings/{name}_{timestamp}.txt')
    blob.upload_from_string(
        f'Happy Pongal, {name}!\n{wish}',
        content_type='text/plain; charset=utf-8',
    )


@app.route('/', methods=['GET', 'POST'])
def index():
    name = None
    wish = None

    if request.method == 'POST':
        raw_name = request.form.get('name', '').strip()
        if raw_name:
            name = html.escape(raw_name)
            wish = random.choice(PONGAL_WISHES)
            save_greeting_to_gcs(name, wish)

    return render_template(
        'index.html', title=app.config['APP_TITLE'], name=name, wish=wish
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=app.config['DEBUG'])
