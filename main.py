from datetime import datetime, timezone
import html
import os
import random
from flask import Flask, render_template, request
from google.cloud import storage

app = Flask(__name__)
app.config.from_pyfile('config.py')

# Dynamic Telugu-English (Tenglish) personalized templates using {name}
TELUGU_ENGLISH_WISHES = [
    (
        'Mee intlo kotha biyyam paalu ponginattu, {name} garu, mee life lo kuda'
        ' santosham, aarogyam mariyu aishwaryam eppudu ponguthu undali.'
        ' Sankranthi Subhakankshalu!'
    ),
    (
        'Hey {name}! Bhogi mantalu mee kashtalanu kalchi, Sankranthi muggulu mee'
        ' intiki kotha velugulu thevalani korukuntunnanu. Happy Sankranthi!'
    ),
    (
        'Kotha panta inti ki vachina ee subha samayam lo, {name} garu, mee'
        ' family antha sukha santhulatho kalakalaladali. Bhogi & Sankranthi'
        ' Subhakankshalu!'
    ),
    (
        'Cheruku gadapala teepi, kotha bellam kammani ruchi laaga, {name} mee'
        ' jeevitham eppudu teeyaga, aanandamga undali. Happy Pongal & Sankranthi!'
    ),
    (
        'Gaalipatam laaga mee aashalu aakasham antha etthu egaraali, {name}!'
        ' Wishing you and your family a super joyful Pedda Panduga!'
    ),
    (
        'Surya Bhagavanuni kiranam mee intlo sukha santhoshala velugulu'
        ' nimpaali, {name} garu. Mee kutumba sabhyulandariki Makara Sankranthi'
        ' Subhakankshalu!'
    ),
    (
        'Inti mundu rangavallulu, gobbemmala sandadi madhya ee Pedda Panduga'
        ' meeku marapurani aanandanni ivvali, {name}! Happy Sankranthi!'
    ),
    (
        'Kotha panta, kotha aashalu, kotha vijayalu — ee Sankranthi nundi'
        ' {name} garu meeru anukunna prathi pani vijayavantham kaavali. Pongalo'
        ' Pongal!'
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
        f'Sankranthi Subhakankshalu, {name}!\n{wish}',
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
            template = random.choice(TELUGU_ENGLISH_WISHES)
            wish = template.format(name=name)
            save_greeting_to_gcs(name, wish)

    return render_template(
        'index.html', title=app.config['APP_TITLE'], name=name, wish=wish
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=app.config['DEBUG'])
