import json
import re
from datetime import datetime
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="第8回 音楽的アクティビティ 演習・確認アプリ",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# 強制ライトモード＆上方ルビ・高コントラストCSS
# ==============================================================================
st.markdown(
    """
    <style>
    :root {
        color-scheme: light !important;
    }
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .stApp {
        background-color: #ffffff !important;
        color: #111827 !important;
    }
    [data-testid="stSidebar"] {
        background-color: #f8fafc !important;
        color: #111827 !important;
    }
    h1, h2, h3, h4, p, li, span, div, label {
        color: #111827;
    }
    /* 入力欄・セレクトボックスのライト固定 */
    .stTextInput input, .stTextArea textarea {
        background-color: #ffffff !important;
        color: #111827 !important;
        border: 1.5px solid #94a3b8 !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #111827 !important;
        border: 1.5px solid #94a3b8 !important;
    }
    div[data-baseweb="popover"] ul, div[data-baseweb="popover"] li {
        background-color: #ffffff !important;
        color: #111827 !important;
    }
    /* ラジオボタン・チェックボックスの高コントラスト */
    div[role="radiogroup"] label, .stCheckbox label {
        background-color: #f8fafc !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        padding: 0.45rem 0.85rem !important;
        margin: 0.2rem 0.3rem 0.2rem 0 !important;
        color: #111827 !important;
    }
    div[role="radiogroup"] label p, .stCheckbox label p {
        color: #111827 !important;
        font-weight: 500 !important;
    }
    /* ボタン基本設定 */
    .stButton > button, .stDownloadButton > button, .stLinkButton > a {
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    /* 選択状態（primary）ボタン：濃い青背景＋白文字を確実に強制 */
    .stButton > button[kind="primary"],
    .stButton > button[data-testid="stBaseButton-primary"],
    button[kind="primary"],
    button[data-testid="stBaseButton-primary"] {
        background-color: #1d4ed8 !important;
        color: #ffffff !important;
        border: 1.5px solid #1e40af !important;
    }
    .stButton > button[kind="primary"] *,
    .stButton > button[data-testid="stBaseButton-primary"] *,
    button[kind="primary"] *,
    button[data-testid="stBaseButton-primary"] *,
    .stButton > button[kind="primary"] p,
    .stButton > button[data-testid="stBaseButton-primary"] p,
    .stButton > button[kind="primary"] span,
    .stButton > button[data-testid="stBaseButton-primary"] span,
    .stButton > button[kind="primary"] div,
    .stButton > button[data-testid="stBaseButton-primary"] div {
        color: #ffffff !important;
    }
    .stButton > button[kind="primary"]:hover,
    .stButton > button[data-testid="stBaseButton-primary"]:hover,
    button[kind="primary"]:hover,
    button[data-testid="stBaseButton-primary"]:hover {
        background-color: #1e40af !important;
        color: #ffffff !important;
    }
    /* 非選択（secondary）・ダウンロード・リンクボタン */
    .stButton > button[kind="secondary"],
    .stButton > button[data-testid="stBaseButton-secondary"],
    button[kind="secondary"],
    button[data-testid="stBaseButton-secondary"],
    .stDownloadButton > button,
    .stLinkButton > a {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border: 1.5px solid #64748b !important;
    }
    .stButton > button[kind="secondary"] *,
    .stButton > button[data-testid="stBaseButton-secondary"] *,
    .stDownloadButton > button *,
    .stLinkButton > a * {
        color: #0f172a !important;
    }
    /* カード類 */
    .hero-card {
        background: linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%);
        border: 1px solid #bfdbfe;
        border-left: 6px solid #1d4ed8;
        border-radius: 10px;
        padding: 1.1rem 1.4rem;
        margin-bottom: 1rem;
        line-height: 2.25;
    }
    .section-card {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-left: 5px solid #0284c7;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.9rem;
        line-height: 2.25;
    }
    .opt-item {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 0.45rem 0.85rem;
        margin-bottom: 0.4rem;
        line-height: 2.2;
        color: #111827 !important;
    }
    .error-box {
        background-color: #fef2f2 !important;
        border: 2.5px solid #dc2626 !important;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
        line-height: 2.2;
        color: #7f1d1d !important;
    }
    .error-box * {
        color: #7f1d1d !important;
    }
    .success-box {
        background-color: #f0fdf4 !important;
        border: 1.5px solid #86efac !important;
        border-left: 6px solid #16a34a !important;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
        line-height: 2.2;
        color: #14532d !important;
    }
    .gloss-card {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-left: 5px solid #0f766e;
        border-radius: 8px;
        padding: 0.85rem 1.1rem;
        margin-bottom: 0.65rem;
        line-height: 2.2;
    }
    /* 上方ルビ */
    ruby {
        ruby-position: over;
        -webkit-ruby-position: before;
    }
    ruby rt {
        font-size: 0.62em;
        color: #334155 !important;
        font-weight: 500;
    }
    code {
        background-color: #e2e8f0 !important;
        color: #0f172a !important;
        padding: 0.1rem 0.35rem;
        border-radius: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 定数・自動保存ディレクトリ
# ==============================================================================
AUTOSAVE_DIR = Path("/tmp/session8_autosave")
AUTOSAVE_DIR.mkdir(parents=True, exist_ok=True)

CLASS_OPTIONS = ["26A", "26B", "27A", "27B", "その他"]
GROUP_OPTIONS = ["個人ワーク", "1班", "2班", "3班", "4班", "5班", "6班", "7班"]


def sanitize_id(sid: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "", sid.strip())


def get_autosave_path(sid: str) -> Path | None:
    clean = sanitize_id(sid)
    if not clean:
        return None
    return AUTOSAVE_DIR / f"{clean}.json"


def save_draft(sid: str, payload: dict) -> None:
    path = get_autosave_path(sid)
    if path is None:
        return
    payload["saved_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def load_draft(sid: str) -> dict | None:
    path = get_autosave_path(sid)
    if path is None or not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


# ==============================================================================
# 問題データ（第8回：音楽的アクティビティ 10問・全漢字上方ルビ）
# ==============================================================================
QUESTIONS = [
    {
        "id": "Q1",
        "type": "single",
        "question_html": (
            "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>ケアにおける"
            "「<ruby>音楽的<rt>おんがくてき</rt></ruby>アクティビティ」の"
            "<ruby>目的<rt>もくてき</rt></ruby>と<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "高齢者ケアにおける「音楽的アクティビティ」の目的と効果として、最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>音程<rt>おんてい</rt></ruby>が<ruby>正<rt>ただ</rt></ruby>しいかどうかを<ruby>厳<rt>きび</rt></ruby>しく<ruby>採点<rt>さいてん</rt></ruby>し、<ruby>歌唱力<rt>かしょうりょく</rt></ruby>だけを<ruby>競<rt>きそ</rt></ruby>う。",
                "plain": "音程が正しいかどうかを厳しく採点し、歌唱力だけを競う。",
            },
            {
                "key": "B",
                "html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>歌<rt>うた</rt></ruby>で<ruby>記憶<rt>きおく</rt></ruby>を<ruby>呼<rt>よ</rt></ruby>び<ruby>覚<rt>さ</rt></ruby>まし、<ruby>心<rt>こころ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>や<ruby>身体<rt>からだ</rt></ruby>の<ruby>刺激<rt>しげき</rt></ruby>につなげる。",
                "plain": "懐かしい歌で記憶を呼び覚まし、心の安定や身体の刺激につなげる。",
            },
            {
                "key": "C",
                "html": "<ruby>最新<rt>さいしん</rt></ruby>の<ruby>難<rt>むずか</rt></ruby>しい<ruby>外国語<rt>がいこくご</rt></ruby>の<ruby>曲<rt>きょく</rt></ruby>を<ruby>早口<rt>はやくち</rt></ruby>で<ruby>暗記<rt>あんき</rt></ruby>させる。",
                "plain": "最新の難しい外国語の曲を早口で暗記させる。",
            },
            {
                "key": "D",
                "html": "<ruby>話<rt>はな</rt></ruby>すことを<ruby>禁止<rt>きんし</rt></ruby>し、<ruby>一人<rt>ひとり</rt></ruby>で<ruby>静<rt>しず</rt></ruby>かに<ruby>楽譜<rt>がくふ</rt></ruby>だけを<ruby>読<rt>よ</rt></ruby>ませる。",
                "plain": "話すことを禁止し、一人で静かに楽譜だけを読ませる。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>曲<rt>きょく</rt></ruby>を<ruby>口<rt>くち</rt></ruby>ずさみながら<ruby>体<rt>からだ</rt></ruby>を<ruby>動<rt>うご</rt></ruby>かすことで、<ruby>心<rt>こころ</rt></ruby>と<ruby>体<rt>からだ</rt></ruby>の<ruby>両方<rt>りょうほう</rt></ruby>を<ruby>刺激<rt>しげき</rt></ruby>します。",
    },
    {
        "id": "Q2",
        "type": "single",
        "question_html": (
            "<ruby>日本<rt>にほん</rt></ruby>の<ruby>童謡<rt>どうよう</rt></ruby>・<ruby>唱歌<rt>しょうか</rt></ruby>"
            "（『ふるさと』など）を<ruby>歌<rt>うた</rt></ruby>う<ruby>前<rt>まえ</rt></ruby>に、"
            "<ruby>歌詞<rt>かし</rt></ruby>の<ruby>背景<rt>はいけい</rt></ruby>にある<ruby>日本<rt>にほん</rt></ruby>の"
            "<ruby>情景<rt>じょうけい</rt></ruby>を<ruby>写真<rt>しゃしん</rt></ruby>で<ruby>見<rt>み</rt></ruby>せる"
            "<ruby>理由<rt>りゆう</rt></ruby>はどれですか？"
        ),
        "question_plain": "日本の童謡・唱歌（『ふるさと』など）を歌う前に、歌詞の背景にある日本の情景を写真で見せる理由はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>歌<rt>うた</rt></ruby>の<ruby>持<rt>も</rt></ruby>つ<ruby>情緒<rt>じょうちょ</rt></ruby>や<ruby>風景<rt>ふうけい</rt></ruby>をイメージしやすくし、<ruby>会話<rt>かいわ</rt></ruby>を<ruby>広<rt>ひろ</rt></ruby>げるため。",
                "plain": "歌の持つ情緒や風景をイメージしやすくし、会話を広げるため。",
            },
            {
                "key": "B",
                "html": "<ruby>写真<rt>しゃしん</rt></ruby>の<ruby>撮影<rt>さつえい</rt></ruby><ruby>技術<rt>ぎじゅつ</rt></ruby>を<ruby>テスト<rt>てすと</rt></ruby>するため。",
                "plain": "写真の撮影技術をテストするため。",
            },
            {
                "key": "C",
                "html": "<ruby>歌<rt>うた</rt></ruby>う<ruby>時間<rt>じかん</rt></ruby>を<ruby>減<rt>へ</rt></ruby>らして<ruby>早<rt>はや</rt></ruby>く<ruby>終<rt>お</rt></ruby>わらせるため。",
                "plain": "歌う時間を減らして早く終わらせるため。",
            },
            {
                "key": "D",
                "html": "<ruby>利用者<rt>りようしゃ</rt></ruby>に<ruby>漢字<rt>かんじ</rt></ruby>の<ruby>書<rt>か</rt></ruby>き<ruby>取<rt>と</rt></ruby>りをさせるため。",
                "plain": "利用者に漢字の書き取りをさせるため。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>情景<rt>じょうけい</rt></ruby>を<ruby>写真<rt>しゃしん</rt></ruby>で<ruby>補足<rt>ほそく</rt></ruby>すると、<ruby>歌<rt>うた</rt></ruby>の<ruby>情緒<rt>じょうちょ</rt></ruby>が<ruby>伝<rt>つた</rt></ruby>わり、<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby><ruby>話<rt>ばなし</rt></ruby>も<ruby>弾<rt>はず</rt></ruby>みます。",
    },
    {
        "id": "Q3",
        "type": "multi",
        "question_html": (
            "<ruby>手<rt>て</rt></ruby><ruby>作<rt>づく</rt></ruby>り<ruby>楽器<rt>がっき</rt></ruby>やタンバリンを<ruby>使<rt>つか</rt></ruby>った"
            "リズム<ruby>体操<rt>たいそう</rt></ruby>の<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "手作り楽器やタンバリンを使ったリズム体操の効果として、適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>腕<rt>うで</rt></ruby>や<ruby>指先<rt>ゆびさき</rt></ruby>を<ruby>動<rt>うご</rt></ruby>かし、バランス<ruby>能力<rt>のうりょく</rt></ruby>や<ruby>集中力<rt>しゅうちゅうりょく</rt></ruby>を<ruby>刺激<rt>しげき</rt></ruby>する。",
                "plain": "腕や指先を動かし、バランス能力や集中力を刺激する。",
            },
            {
                "key": "B",
                "html": "みんなで<ruby>音<rt>おと</rt></ruby>を<ruby>合<rt>あ</rt></ruby>わせることで<ruby>楽<rt>たの</rt></ruby>しさや<ruby>交流<rt>こうりゅう</rt></ruby>が<ruby>生<rt>う</rt></ruby>まれる。",
                "plain": "みんなで音を合わせることで楽しさや交流が生まれる。",
            },
            {
                "key": "C",
                "html": "<ruby>心疾患<rt>しんしっかん</rt></ruby>が<ruby>一晩<rt>ひとばん</rt></ruby>で<ruby>完治<rt>かんち</rt></ruby>する。",
                "plain": "心疾患が一晩で完治する。",
            },
            {
                "key": "D",
                "html": "<ruby>気分<rt>きぶん</rt></ruby><ruby>転換<rt>てんかん</rt></ruby>になり、<ruby>生活<rt>せいかつ</rt></ruby>の<ruby>活気<rt>かっき</rt></ruby>が<ruby>引<rt>ひ</rt></ruby>き<ruby>出<rt>だ</rt></ruby>される。",
                "plain": "気分転換になり、生活の活気が引き出される。",
            },
        ],
        "answer": ["A", "B", "D"],
        "explanation_html": "<ruby>身体<rt>しんたい</rt></ruby>・<ruby>認知<rt>にんち</rt></ruby>・<ruby>情緒<rt>じょうちょ</rt></ruby>・<ruby>社会性<rt>しゃかいせい</rt></ruby>への<ruby>刺激<rt>しげき</rt></ruby>が<ruby>期待<rt>きたい</rt></ruby>できます。",
    },
    {
        "id": "Q4",
        "type": "single",
        "question_html": (
            "<ruby>転倒<rt>てんとう</rt></ruby>リスクがある<ruby>高齢者<rt>こうれいしゃ</rt></ruby>がリズム<ruby>体操<rt>たいそう</rt></ruby>に"
            "<ruby>参加<rt>さんか</rt></ruby>する<ruby>際<rt>さい</rt></ruby>の<ruby>安全<rt>あんぜん</rt></ruby><ruby>配慮<rt>はいりょ</rt></ruby>として、"
            "<ruby>正<rt>ただ</rt></ruby>しいものはどれですか？"
        ),
        "question_plain": "転倒リスクがある高齢者がリズム体操に参加する際の安全配慮として、正しいものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>全員<rt>ぜんいん</rt></ruby>に<ruby>立<rt>た</rt></ruby>って<ruby>大<rt>おお</rt></ruby>きくジャンプしてもらい、<ruby>運動量<rt>うんどうりょう</rt></ruby>を<ruby>増<rt>ふ</rt></ruby>やす。",
                "plain": "全員に立って大きくジャンプしてもらい、運動量を増やす。",
            },
            {
                "key": "B",
                "html": "<ruby>椅子<rt>いす</rt></ruby>に<ruby>座<rt>すわ</rt></ruby>ったまま<ruby>実施<rt>じっし</rt></ruby>し、<ruby>一人<rt>ひとり</rt></ruby>ひとりのペースに<ruby>合<rt>あ</rt></ruby>わせる。",
                "plain": "椅子に座ったまま実施し、一人ひとりのペースに合わせる。",
            },
            {
                "key": "C",
                "html": "タンバリンを<ruby>遠<rt>とお</rt></ruby>くへ<ruby>投<rt>な</rt></ruby>げて、<ruby>走<rt>はし</rt></ruby>って<ruby>拾<rt>ひろ</rt></ruby>いに<ruby>行<rt>い</rt></ruby>くゲームにする。",
                "plain": "タンバリンを遠くへ投げて、走って拾いに行くゲームにする。",
            },
            {
                "key": "D",
                "html": "<ruby>休憩<rt>きゅうけい</rt></ruby>をとらずに60<ruby>分間<rt>ふんかん</rt></ruby><ruby>連続<rt>れんぞく</rt></ruby>で<ruby>踊<rt>おど</rt></ruby>り<ruby>続<rt>つづ</rt></ruby>ける。",
                "plain": "休憩をとらずに60分間連続で踊り続ける。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>椅子<rt>いす</rt></ruby><ruby>座位<rt>ざい</rt></ruby>での<ruby>実施<rt>じっし</rt></ruby>と<ruby>個別<rt>こべつ</rt></ruby>ペースへの<ruby>調整<rt>ちょうせい</rt></ruby>が<ruby>転倒<rt>てんとう</rt></ruby><ruby>予防<rt>よぼう</rt></ruby>の<ruby>基本<rt>きほん</rt></ruby>です。",
    },
    {
        "id": "Q5",
        "type": "single",
        "question_html": (
            "<ruby>心疾患<rt>しんしっかん</rt></ruby>などがある<ruby>利用者<rt>りようしゃ</rt></ruby>が<ruby>音楽<rt>おんがく</rt></ruby>"
            "<ruby>体操<rt>たいそう</rt></ruby>に<ruby>参加<rt>さんか</rt></ruby>する<ruby>場合<rt>ばあい</rt></ruby>、"
            "<ruby>実施前<rt>じっしまえ</rt></ruby>・<ruby>実施中<rt>じっしちゅう</rt></ruby>に<ruby>確認<rt>かくにん</rt></ruby>すべきことはどれですか？"
        ),
        "question_plain": "心疾患などがある利用者が音楽体操に参加する場合、実施前・実施中に確認すべきことはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>事前<rt>じぜん</rt></ruby>の<ruby>血圧<rt>けつあつ</rt></ruby>・<ruby>脈拍<rt>みゃくはく</rt></ruby>と、<ruby>活動中<rt>かつどうちゅう</rt></ruby>の<ruby>呼吸<rt>こきゅう</rt></ruby>・<ruby>表情<rt>ひょうじょう</rt></ruby>の<ruby>変化<rt>へんか</rt></ruby>。",
                "plain": "事前の血圧・脈拍と、活動中の呼吸・表情の変化。",
            },
            {
                "key": "B",
                "html": "<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>預金<rt>よきん</rt></ruby><ruby>残高<rt>ざんだか</rt></ruby>と<ruby>出身<rt>しゅっしん</rt></ruby><ruby>小学校<rt>しょうがっこう</rt></ruby>の<ruby>名前<rt>なまえ</rt></ruby>。",
                "plain": "利用者の預金残高と出身小学校の名前。",
            },
            {
                "key": "C",
                "html": "その<ruby>日<rt>ひ</rt></ruby>のテレビ<ruby>番組<rt>ばんぐみ</rt></ruby>の<ruby>視聴率<rt>しちょうりつ</rt></ruby>。",
                "plain": "その日のテレビ番組の視聴率。",
            },
            {
                "key": "D",
                "html": "<ruby>楽器<rt>がっき</rt></ruby>の<ruby>値段<rt>ねだん</rt></ruby>と<ruby>購入<rt>こうにゅう</rt></ruby>した<ruby>店<rt>みせ</rt></ruby>の<ruby>住所<rt>じゅうしょ</rt></ruby>。",
                "plain": "楽器の値段と購入した店の住所。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>事前<rt>じぜん</rt></ruby>のバイタル<ruby>確認<rt>かくにん</rt></ruby>（<ruby>血圧<rt>けつあつ</rt></ruby>・<ruby>脈拍<rt>みゃくはく</rt></ruby>）と、<ruby>活動中<rt>かつどうちゅう</rt></ruby>の<ruby>呼吸<rt>こきゅう</rt></ruby>・<ruby>表情<rt>ひょうじょう</rt></ruby>の<ruby>観察<rt>かんさつ</rt></ruby>が<ruby>不可欠<rt>ふかけつ</rt></ruby>です。",
    },
    {
        "id": "Q6",
        "type": "multi",
        "question_html": (
            "<ruby>車椅子<rt>くるまいす</rt></ruby>を<ruby>使用<rt>しよう</rt></ruby>している<ruby>利用者<rt>りようしゃ</rt></ruby>が"
            "リズム<ruby>体操<rt>たいそう</rt></ruby>に<ruby>参加<rt>さんか</rt></ruby>する<ruby>際<rt>さい</rt></ruby>の"
            "<ruby>安全<rt>あんぜん</rt></ruby>チェックとして<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "車椅子を使用している利用者がリズム体操に参加する際の安全チェックとして適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>左右<rt>さゆう</rt></ruby>の<ruby>駐車<rt>ちゅうしゃ</rt></ruby>ブレーキを<ruby>確実<rt>かくじつ</rt></ruby>にロックする。",
                "plain": "左右の駐車ブレーキを確実にロックする。",
            },
            {
                "key": "B",
                "html": "フットサポートを<ruby>上<rt>あ</rt></ruby>げ、<ruby>足<rt>あし</rt></ruby>の<ruby>裏<rt>うら</rt></ruby>を<ruby>床<rt>ゆか</rt></ruby>につける（<ruby>足底接地<rt>そくていせっち</rt></ruby>）。",
                "plain": "フットサポートを上げ、足の裏を床につける（足底接地）。",
            },
            {
                "key": "C",
                "html": "<ruby>駆動輪<rt>くどうりん</rt></ruby>に<ruby>手<rt>て</rt></ruby>や<ruby>衣服<rt>いふく</rt></ruby>が<ruby>巻<rt>ま</rt></ruby>き<ruby>込<rt>こ</rt></ruby>まれないか<ruby>確認<rt>かくにん</rt></ruby>する。",
                "plain": "駆動輪に手や衣服が巻き込まれないか確認する。",
            },
            {
                "key": "D",
                "html": "ブレーキを<ruby>外<rt>はず</rt></ruby>して<ruby>車椅子<rt>くるまいす</rt></ruby>を<ruby>動<rt>うご</rt></ruby>かしながら<ruby>演奏<rt>えんそう</rt></ruby>させる。",
                "plain": "ブレーキを<ruby>外<rt>はず</rt></ruby>して車椅子を動かしながら演奏させる。",
            },
        ],
        "answer": ["A", "B", "C"],
        "explanation_html": "<ruby>駐車<rt>ちゅうしゃ</rt></ruby>ブレーキ・<ruby>足底接地<rt>そくていせっち</rt></ruby>・<ruby>巻<rt>ま</rt></ruby>き<ruby>込<rt>こ</rt></ruby>み<ruby>防止<rt>ぼうし</rt></ruby>の3つが<ruby>重要<rt>じゅうよう</rt></ruby>です。",
    },
    {
        "id": "Q7",
        "type": "single",
        "question_html": (
            "<ruby>支援者<rt>しえんしゃ</rt></ruby>が<ruby>高齢<rt>こうれい</rt></ruby>の<ruby>参加者<rt>さんかしゃ</rt></ruby>に"
            "「やさしい<ruby>日本語<rt>にほんご</rt></ruby>」でリズム<ruby>体操<rt>たいそう</rt></ruby>の"
            "<ruby>指示<rt>しじ</rt></ruby>を<ruby>出<rt>だ</rt></ruby>すとき、<ruby>最<rt>もっと</rt></ruby>も<ruby>良<rt>よ</rt></ruby>い<ruby>言<rt>い</rt></ruby>い<ruby>方<rt>かた</rt></ruby>はどれですか？"
        ),
        "question_plain": "支援者が高齢の参加者に「やさしい日本語」でリズム体操の指示を出すとき、最も良い言い方はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "「<ruby>右<rt>みぎ</rt></ruby>と<ruby>左<rt>ひだり</rt></ruby>を<ruby>交互<rt>こうご</rt></ruby>に<ruby>振<rt>ふ</rt></ruby>りながら<ruby>同時<rt>どうじ</rt></ruby>に<ruby>深呼吸<rt>しんこきゅう</rt></ruby>し、3<ruby>拍子<rt>びょうし</rt></ruby>で<ruby>足踏<rt>あしぶ</rt></ruby>みしてください。」",
                "plain": "「右と左を交互に振りながら同時に深呼吸し、3拍子で足踏みしてください。」",
            },
            {
                "key": "B",
                "html": "「はい、<ruby>右手<rt>みぎて</rt></ruby>を<ruby>上<rt>あ</rt></ruby>げます。いち、に、さん！」（<ruby>短<rt>みじか</rt></ruby>く<ruby>具体的<rt>ぐたいてき</rt></ruby>に1つずつ）",
                "plain": "「はい、右手を上げます。いち、に、さん！」（短く具体的に1つずつ）",
            },
            {
                "key": "C",
                "html": "<ruby>声<rt>こえ</rt></ruby>を<ruby>出<rt>だ</rt></ruby>さずに<ruby>早口<rt>はやくち</rt></ruby>の<ruby>メモ<rt>めも</rt></ruby>だけ<ruby>配<rt>くば</rt></ruby>る。",
                "plain": "声を出さずに早口のメモだけ配る。",
            },
            {
                "key": "D",
                "html": "<ruby>背中<rt>せなか</rt></ruby>を<ruby>向<rt>む</rt></ruby>けたまま<ruby>小<rt>ちい</rt></ruby>さな<ruby>声<rt>こえ</rt></ruby>でつぶやく。",
                "plain": "背中を向けたまま小さな声でつぶやく。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>短<rt>みじか</rt></ruby>く<ruby>具体的<rt>ぐたいてき</rt></ruby>なフレーズで1つずつ<ruby>伝<rt>つた</rt></ruby>え、<ruby>動作<rt>どうさ</rt></ruby>と<ruby>言葉<rt>ことば</rt></ruby>を<ruby>一致<rt>いっち</rt></ruby>させます。",
    },
    {
        "id": "Q8",
        "type": "single",
        "question_html": (
            "<ruby>認知症<rt>にんちしょう</rt></ruby>の<ruby>方<rt>かた</rt></ruby>が<ruby>歌詞<rt>かし</rt></ruby>や"
            "リズムを<ruby>間違<rt>まちが</rt></ruby>えてしまったときの<ruby>対応<rt>たいおう</rt></ruby>として、"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "認知症の方が歌詞やリズムを間違えてしまったときの対応として、適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "「<ruby>違<rt>ちが</rt></ruby>いますよ」と<ruby>音楽<rt>おんがく</rt></ruby>を<ruby>止<rt>と</rt></ruby>めてやり<ruby>直<rt>なお</rt></ruby>させる。",
                "plain": "「違いますよ」と音楽を止めてやり直させる。",
            },
            {
                "key": "B",
                "html": "<ruby>間違<rt>まちが</rt></ruby>いを<ruby>指摘<rt>してき</rt></ruby>せず、「いいリズムですね！」と<ruby>笑顔<rt>えがお</rt></ruby>で<ruby>楽<rt>たの</rt></ruby>しさを<ruby>優先<rt>ゆうせん</rt></ruby>する。",
                "plain": "間違いを指摘せず、「いいリズムですね！」と笑顔で楽しさを優先する。",
            },
            {
                "key": "C",
                "html": "<ruby>楽器<rt>がっき</rt></ruby>を<ruby>取<rt>と</rt></ruby>り<ruby>上<rt>あ</rt></ruby>げて<ruby>見<rt>み</rt></ruby>ているだけにする。",
                "plain": "楽器を取り上げて見ているだけにする。",
            },
            {
                "key": "D",
                "html": "<ruby>他<rt>ほか</rt></ruby>の<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>前<rt>まえ</rt></ruby>で<ruby>注意<rt>ちゅうい</rt></ruby>する。",
                "plain": "他の利用者の前で注意する。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>正確<rt>せいかく</rt></ruby>さよりも<ruby>楽<rt>たの</rt></ruby>しさと<ruby>安心感<rt>あんしんかん</rt></ruby>を<ruby>優先<rt>ゆうせん</rt></ruby>し、<ruby>肯定的<rt>こうていてき</rt></ruby>に<ruby>声<rt>こえ</rt></ruby>かけします。",
    },
    {
        "id": "Q9",
        "type": "single",
        "question_html": (
            "<ruby>活動後<rt>かつどうご</rt></ruby>の<ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>り（PDCAサイクル）で、"
            "<ruby>合唱<rt>がっしょう</rt></ruby>のときに<ruby>笑顔<rt>えがお</rt></ruby>が<ruby>多<rt>おお</rt></ruby>く<ruby>見<rt>み</rt></ruby>られた<ruby>曲<rt>きょく</rt></ruby>があった<ruby>場合<rt>ばあい</rt></ruby>、"
            "どのように<ruby>活用<rt>かつよう</rt></ruby>しますか？"
        ),
        "question_plain": "活動後の振り返り（PDCAサイクル）で、合唱のときに笑顔が多く見られた曲があった場合、どのように活用しますか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>記録<rt>きろく</rt></ruby>に<ruby>残<rt>のこ</rt></ruby>し、<ruby>次回<rt>じかい</rt></ruby><ruby>以降<rt>いこう</rt></ruby>の<ruby>選曲<rt>せんきょく</rt></ruby>やプログラム<ruby>改善<rt>かいぜん</rt></ruby>に<ruby>取<rt>と</rt></ruby>り<ruby>入<rt>い</rt></ruby>れる。",
                "plain": "記録に残し、次回以降の選曲やプログラム改善に取り入れる。",
            },
            {
                "key": "B",
                "html": "<ruby>同<rt>おな</rt></ruby>じ<ruby>曲<rt>きょく</rt></ruby>は<ruby>二度<rt>にど</rt></ruby>と<ruby>使<rt>つか</rt></ruby>わないように<ruby>禁止<rt>きんし</rt></ruby>する。",
                "plain": "同じ曲は二度と使わないように禁止する。",
            },
            {
                "key": "C",
                "html": "<ruby>職員<rt>しょくいん</rt></ruby>の<ruby>好<rt>す</rt></ruby>きな<ruby>曲<rt>きょく</rt></ruby>だけに<ruby>変更<rt>へんこう</rt></ruby>する。",
                "plain": "職員の好きな曲だけに変更する。",
            },
            {
                "key": "D",
                "html": "<ruby>反応<rt>はんのう</rt></ruby>は<ruby>記録<rt>きろく</rt></ruby>せず、<ruby>毎回<rt>まいかい</rt></ruby>ランダムに<ruby>決<rt>き</rt></ruby>める。",
                "plain": "反応は記録せず、毎回ランダムに決める。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>笑顔<rt>えがお</rt></ruby>や<ruby>反応<rt>はんのう</rt></ruby>を<ruby>記録<rt>きろく</rt></ruby>し、<ruby>次回<rt>じかい</rt></ruby>の<ruby>計画<rt>けいかく</rt></ruby>に<ruby>反映<rt>はんえい</rt></ruby>するのがPDCAサイクルです。",
    },
    {
        "id": "Q10",
        "type": "single",
        "question_html": (
            "<ruby>人数<rt>にんずう</rt></ruby>や<ruby>場所<rt>ばしょ</rt></ruby>に<ruby>制約<rt>せいやく</rt></ruby>がある<ruby>介護<rt>かいご</rt></ruby><ruby>現場<rt>げんば</rt></ruby>で"
            "<ruby>音楽<rt>おんがく</rt></ruby>アクティビティを<ruby>始<rt>はじ</rt></ruby>める<ruby>際<rt>さい</rt></ruby>の"
            "<ruby>現実的<rt>げんじつてき</rt></ruby>な<ruby>工夫<rt>くふう</rt></ruby>はどれですか？"
        ),
        "question_plain": "人数や場所に制約がある介護現場で音楽アクティビティを始める際の現実的な工夫はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>週<rt>しゅう</rt></ruby>1<ruby>回<rt>かい</rt></ruby>20<ruby>分<rt>ふん</rt></ruby>ほどの<ruby>簡単<rt>かんたん</rt></ruby>な<ruby>活動<rt>かつどう</rt></ruby>から<ruby>始<rt>はじ</rt></ruby>め、<ruby>慣<rt>な</rt></ruby>れたら<ruby>少<rt>すこ</rt></ruby>しずつ<ruby>増<rt>ふ</rt></ruby>やす。",
                "plain": "週1回20分ほどの簡単な活動から始め、慣れたら少しずつ増やす。",
            },
            {
                "key": "B",
                "html": "<ruby>毎日<rt>まいにち</rt></ruby>3<ruby>時間<rt>じかん</rt></ruby>の<ruby>大<rt>だい</rt></ruby>コンサートを<ruby>無理<rt>むり</rt></ruby>に<ruby>開催<rt>かいさい</rt></ruby>する。",
                "plain": "毎日3時間の大コンサートを無理に開催する。",
            },
            {
                "key": "C",
                "html": "<ruby>職員<rt>しょくいん</rt></ruby>1<ruby>人<rt>ひとり</rt></ruby>だけで50<ruby>人<rt>にん</rt></ruby>の<ruby>立<rt>た</rt></ruby>ち<ruby>踊<rt>おど</rt></ruby>りを<ruby>見守<rt>みまも</rt></ruby>る。",
                "plain": "職員1人だけで50人の立ち踊りを見守る。",
            },
            {
                "key": "D",
                "html": "<ruby>道具<rt>どうぐ</rt></ruby>が<ruby>揃<rt>そろ</rt></ruby>うまで<ruby>何年<rt>なんねん</rt></ruby>も<ruby>実施<rt>じっし</rt></ruby>しない。",
                "plain": "道具が揃うまで何年も実施しない。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>無理<rt>むり</rt></ruby>のない<ruby>時間<rt>じかん</rt></ruby>（<ruby>週<rt>しゅう</rt></ruby>1<ruby>回<rt>かい</rt></ruby>20<ruby>分<rt>ふん</rt></ruby>ほど）から<ruby>始<rt>はじ</rt></ruby>めて<ruby>継続<rt>けいぞく</rt></ruby>することが<ruby>大切<rt>たいせつ</rt></ruby>です。",
    },
]

# ==============================================================================
# 留学生向け「やさしい日本語」用語集（全漢字上方ルビ）
# ==============================================================================
GLOSSARY = [
    {
        "keyword": "童謡・唱歌 どうよう しょうか ふるさと",
        "term_html": "<ruby>童謡<rt>どうよう</rt></ruby>・<ruby>唱歌<rt>しょうか</rt></ruby>",
        "easy_html": "<ruby>昔<rt>むかし</rt></ruby>から<ruby>日本<rt>にほん</rt></ruby>の<ruby>子<rt>こ</rt></ruby>どもたちが<ruby>歌<rt>うた</rt></ruby>ってきた<ruby>歌<rt>うた</rt></ruby>（『ふるさと』など）。",
        "care_html": "<ruby>お年寄<rt>としよ</rt></ruby>りが<ruby>昔<rt>むかし</rt></ruby>を<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>だ</rt></ruby>しやすく、<ruby>一緒<rt>いっしょ</rt></ruby>に<ruby>歌<rt>うた</rt></ruby>いやすいです。",
    },
    {
        "keyword": "情景 じょうけい 風景 ふうけい 背景",
        "term_html": "<ruby>情景<rt>じょうけい</rt></ruby>",
        "easy_html": "<ruby>歌<rt>うた</rt></ruby>や<ruby>言葉<rt>ことば</rt></ruby>の<ruby>中<rt>なか</rt></ruby>に<ruby>出<rt>で</rt></ruby>てくる<ruby>風景<rt>ふうけい</rt></ruby>や<ruby>場面<rt>ばめん</rt></ruby>（<ruby>山<rt>やま</rt></ruby>・<ruby>川<rt>かわ</rt></ruby>・<ruby>季節<rt>きせつ</rt></ruby>など）。",
        "care_html": "<ruby>写真<rt>しゃしん</rt></ruby>を<ruby>見<rt>み</rt></ruby>せると、<ruby>意味<rt>いみ</rt></ruby>や<ruby>気持<rt>きも</rt></ruby>ちが<ruby>伝<rt>つた</rt></ruby>わりやすくなります。",
    },
    {
        "keyword": "情緒 じょうちょ 気持ち 安定 あんてい",
        "term_html": "<ruby>情緒<rt>じょうちょ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>",
        "easy_html": "<ruby>不安<rt>ふあん</rt></ruby>やイライラが<ruby>減<rt>へ</rt></ruby>って、<ruby>心<rt>こころ</rt></ruby>が<ruby>落<rt>お</rt></ruby>ち<ruby>着<rt>つ</rt></ruby>くこと。",
        "care_html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>音楽<rt>おんがく</rt></ruby>を<ruby>聴<rt>き</rt></ruby>くと、<ruby>安心<rt>あんしん</rt></ruby>して<ruby>穏<rt>おだ</rt></ruby>やかな<ruby>気持ち<rt>きもち</rt></ruby>になります。",
    },
    {
        "keyword": "バイタルサイン 血圧 脈拍 呼吸 観察",
        "term_html": "バイタルサイン（<ruby>血圧<rt>けつあつ</rt></ruby>・<ruby>脈拍<rt>みゃくはく</rt></ruby>・<ruby>呼吸<rt>こきゅう</rt></ruby>）",
        "easy_html": "<ruby>体<rt>からだ</rt></ruby>が<ruby>元気<rt>げんき</rt></ruby>かどうかを<ruby>調<rt>しら</rt></ruby>べる<ruby>大切<rt>たいせつ</rt></ruby>なサイン。",
        "care_html": "<ruby>体操<rt>たいそう</rt></ruby>の<ruby>前<rt>まえ</rt></ruby>に<ruby>確認<rt>かくにん</rt></ruby>し、<ruby>苦<rt>くる</rt></ruby>しそうなときはすぐに<ruby>休憩<rt>きゅうけい</rt></ruby>します。",
    },
    {
        "keyword": "足底接地 そくていせっち 車椅子 くるまいす ブレーキ 転倒",
        "term_html": "<ruby>足底接地<rt>そくていせっち</rt></ruby>",
        "easy_html": "<ruby>椅子<rt>いす</rt></ruby>や<ruby>車椅子<rt>くるまいす</rt></ruby>に<ruby>座<rt>すわ</rt></ruby>ったとき、<ruby>両足<rt>りょうあし</rt></ruby>の<ruby>裏<rt>うら</rt></ruby>をしっかり<ruby>床<rt>ゆか</rt></ruby>につけること。",
        "care_html": "<ruby>体<rt>からだ</rt></ruby>が<ruby>安定<rt>あんてい</rt></ruby>し、<ruby>前<rt>まえ</rt></ruby>に<ruby>転<rt>ころ</rt></ruby>ぶのを<ruby>防<rt>ふせ</rt></ruby>ぎます。",
    },
    {
        "keyword": "PDCAサイクル 振り返り ふりかえり 改善 かいぜん",
        "term_html": "PDCAサイクル（<ruby>計画<rt>けいかく</rt></ruby>・<ruby>実施<rt>じっし</rt></ruby>・<ruby>評価<rt>ひょうか</rt></ruby>・<ruby>改善<rt>かいぜん</rt></ruby>）",
        "easy_html": "「やってみて、どうだったかを<ruby>考<rt>かんが</rt></ruby>えて、<ruby>次<rt>つぎ</rt></ruby>をもっと<ruby>良<rt>よ</rt></ruby>くすること」。",
        "care_html": "<ruby>笑顔<rt>えがお</rt></ruby>が<ruby>多<rt>おお</rt></ruby>かった<ruby>曲<rt>きょく</rt></ruby>を<ruby>記録<rt>きろく</rt></ruby>して、<ruby>次回<rt>じかい</rt></ruby>のプログラムに<ruby>活<rt>い</rt></ruby>かします。",
    },
    {
        "keyword": "個別性 こべつせい ペース 疲労度 ひろうど",
        "term_html": "<ruby>個別性<rt>こべつせい</rt></ruby>への<ruby>配慮<rt>はいりょ</rt></ruby>",
        "easy_html": "<ruby>一人<rt>ひとり</rt></ruby>ひとりの<ruby>体力<rt>たいりょく</rt></ruby>や<ruby>好<rt>す</rt></ruby>きなことに<ruby>合<rt>あ</rt></ruby>わせること。",
        "care_html": "<ruby>疲<rt>つか</rt></ruby>れやすい<ruby>方<rt>かた</rt></ruby>は<ruby>途中<rt>とちゅう</rt></ruby>で<ruby>休<rt>やす</rt></ruby>んでもOKにするなど、<ruby>無理<rt>むり</rt></ruby>をさせません。",
    },
]

# ==============================================================================
# セッション状態初期化（タブ切り替え時のウィジェット消去を完全防止）
# ==============================================================================
PERSISTENT_DEFAULTS = {
    "saved_class_choice": None,
    "saved_other_class": "",
    "saved_group_no": "個人ワーク",
    "saved_student_id": "",
    "saved_student_name": "",
    "saved_ws_scene": "",
    "saved_ws_instrument": "",
    "saved_ws_safety_checks": [],
    "saved_ws_voice": "",
    "saved_refl_good": "",
    "saved_refl_next": "",
    "saved_glossary_kw": "",
}
for q in QUESTIONS:
    if q["type"] == "single":
        PERSISTENT_DEFAULTS[f"saved_ans_{q['id']}"] = None
    else:
        for opt_k in ["A", "B", "C", "D"]:
            PERSISTENT_DEFAULTS[f"saved_ans_{q['id']}_{opt_k}"] = False

WIDGET_KEY_PAIRS = [
    ("class_choice", "saved_class_choice"),
    ("other_class", "saved_other_class"),
    ("group_no", "saved_group_no"),
    ("student_id", "saved_student_id"),
    ("student_name", "saved_student_name"),
    ("ws_scene", "saved_ws_scene"),
    ("ws_instrument", "saved_ws_instrument"),
    ("ws_safety_checks", "saved_ws_safety_checks"),
    ("ws_voice", "saved_ws_voice"),
    ("refl_good", "saved_refl_good"),
    ("refl_next", "saved_refl_next"),
    ("glossary_kw", "saved_glossary_kw"),
]
for q in QUESTIONS:
    if q["type"] == "single":
        WIDGET_KEY_PAIRS.append((f"ans_{q['id']}", f"saved_ans_{q['id']}"))
    else:
        for opt_k in ["A", "B", "C", "D"]:
            WIDGET_KEY_PAIRS.append((f"ans_{q['id']}_{opt_k}", f"saved_ans_{q['id']}_{opt_k}"))

for sk, dv in PERSISTENT_DEFAULTS.items():
    if sk not in st.session_state:
        st.session_state[sk] = dv

if "active_tab" not in st.session_state:
    st.session_state.active_tab = "tab1"

if "restore_feedback" not in st.session_state:
    st.session_state.restore_feedback = None


def sync_back(widget_key: str, saved_key: str) -> None:
    if widget_key in st.session_state:
        st.session_state[saved_key] = st.session_state[widget_key]


def save_all_visible_to_saved() -> None:
    for w_key, s_key in WIDGET_KEY_PAIRS:
        if w_key in st.session_state:
            st.session_state[s_key] = st.session_state[w_key]


def switch_tab(target_tab: str) -> None:
    save_all_visible_to_saved()
    st.session_state.active_tab = target_tab


def ensure_widget_state(widget_key: str, saved_key: str) -> None:
    if widget_key not in st.session_state:
        st.session_state[widget_key] = st.session_state[saved_key]


def restore_draft_callback() -> None:
    """ウィジェット描画前に実行されるコールバックで安全にデータを復元する。"""
    sid = st.session_state.get("student_id", st.session_state.get("saved_student_id", ""))
    draft = load_draft(sid)
    if not draft:
        st.session_state["restore_feedback"] = ("warning", "この がくせきばんごう の ほぞんデータは まだありません。")
        return

    if draft.get("class_choice") in CLASS_OPTIONS:
        st.session_state["saved_class_choice"] = draft["class_choice"]
        st.session_state["class_choice"] = draft["class_choice"]
    if draft.get("other_class") is not None:
        st.session_state["saved_other_class"] = draft["other_class"]
        st.session_state["other_class"] = draft["other_class"]
    if draft.get("group_no") in GROUP_OPTIONS:
        st.session_state["saved_group_no"] = draft["group_no"]
        st.session_state["group_no"] = draft["group_no"]
    if draft.get("student_name") is not None:
        st.session_state["saved_student_name"] = draft["student_name"]
        st.session_state["student_name"] = draft["student_name"]

    for k in ["ws_scene", "ws_instrument", "ws_safety_checks", "ws_voice", "refl_good", "refl_next"]:
        if k in draft:
            st.session_state[f"saved_{k}"] = draft[k]
            st.session_state[k] = draft[k]

    for q in QUESTIONS:
        qk = f"ans_{q['id']}"
        if q["type"] == "single" and qk in draft:
            st.session_state[f"saved_{qk}"] = draft[qk]
            st.session_state[qk] = draft[qk]
        elif q["type"] == "multi":
            for opt_k in ["A", "B", "C", "D"]:
                mk = f"ans_{q['id']}_{opt_k}"
                if mk in draft:
                    st.session_state[f"saved_{mk}"] = draft[mk]
                    st.session_state[mk] = draft[mk]

    st.session_state["restore_feedback"] = ("success", f"ふくげん しました（ほぞん じこく：{draft.get('saved_at', '')}）")


# ==============================================================================
# タイトルヘッダー
# ==============================================================================
st.markdown(
    """
    <div class="hero-card">
        <h2 style="margin:0;">🎵 <ruby>第<rt>だい</rt></ruby>8<ruby>回<rt>かい</rt></ruby> <ruby>音楽的<rt>おんがくてき</rt></ruby>アクティビティ</h2>
        <p style="margin:0.35rem 0 0 0;">
            <ruby>介護福祉士<rt>かいごふくしし</rt></ruby><ruby>養成<rt>ようせい</rt></ruby><ruby>課程<rt>かてい</rt></ruby> 1<ruby>年次<rt>ねんじ</rt></ruby> ｜
            <ruby>童謡<rt>どうよう</rt></ruby>・<ruby>唱歌<rt>しょうか</rt></ruby>『ふるさと』＆ リズム<ruby>体操<rt>たいそう</rt></ruby> ワーク・<ruby>確認<rt>かくにん</rt></ruby>テスト
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 学生基本情報＆データ保護（自動保存・復元）
# ==============================================================================
st.markdown(
    "### 👤 <ruby>学生<rt>がくせい</rt></ruby><ruby>基本<rt>きほん</rt></ruby><ruby>情報<rt>じょうほう</rt></ruby>（<ruby>自動<rt>じどう</rt></ruby><ruby>保存<rt>ほぞん</rt></ruby>・<ruby>復元<rt>ふくげん</rt></ruby>）",
    unsafe_allow_html=True,
)

col_s1, col_s2, col_s3, col_s4 = st.columns([1.2, 1.1, 1.2, 1.2])

with col_s1:
    st.markdown("**<ruby>クラス<rt>くらす</rt></ruby><ruby>名<rt>めい</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）**", unsafe_allow_html=True)
    ensure_widget_state("class_choice", "saved_class_choice")
    class_choice = st.selectbox(
        "くらすめい",
        CLASS_OPTIONS,
        placeholder="えらんでください",
        key="class_choice",
        on_change=sync_back,
        args=("class_choice", "saved_class_choice"),
        label_visibility="collapsed",
    )
    other_class = ""
    if class_choice == "その他":
        ensure_widget_state("other_class", "saved_other_class")
        other_class = st.text_input(
            "そのた くらすめい",
            placeholder="例：26C",
            key="other_class",
            on_change=sync_back,
            args=("other_class", "saved_other_class"),
            label_visibility="collapsed",
        )
    class_name = other_class.strip() if class_choice == "その他" else (class_choice or "")

with col_s2:
    st.markdown(
        "**グループ<ruby>番号<rt>ばんごう</rt></ruby>**（<ruby>個人<rt>こじん</rt></ruby>／1〜7<ruby>班<rt>はん</rt></ruby>）",
        unsafe_allow_html=True,
    )
    ensure_widget_state("group_no", "saved_group_no")
    group_no = st.selectbox(
        "ぐるーぷばんごう",
        GROUP_OPTIONS,
        key="group_no",
        on_change=sync_back,
        args=("group_no", "saved_group_no"),
        label_visibility="collapsed",
    )

with col_s3:
    st.markdown("**<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）**", unsafe_allow_html=True)
    ensure_widget_state("student_id", "saved_student_id")
    student_id = st.text_input(
        "がくせきばんごう",
        placeholder="9269xxxx",
        key="student_id",
        on_change=sync_back,
        args=("student_id", "saved_student_id"),
        label_visibility="collapsed",
    )

with col_s4:
    st.markdown("**<ruby>氏名<rt>しめい</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）**", unsafe_allow_html=True)
    ensure_widget_state("student_name", "saved_student_name")
    student_name = st.text_input(
        "しめい",
        placeholder="ニックネーム",
        key="student_name",
        on_change=sync_back,
        args=("student_name", "saved_student_name"),
        label_visibility="collapsed",
    )

# 復元ボタン＆自動保存ステータス
col_r1, col_r2 = st.columns([1.4, 2.6])
with col_r1:
    st.button(
        "🔄 ほぞんした データを ふくげんする",
        use_container_width=True,
        on_click=restore_draft_callback,
    )
    if st.session_state.get("restore_feedback"):
        fb_type, fb_msg = st.session_state["restore_feedback"]
        if fb_type == "success":
            st.success(fb_msg)
        else:
            st.warning(fb_msg)
        st.session_state["restore_feedback"] = None

with col_r2:
    if sanitize_id(student_id):
        st.markdown(
            f"<div style='padding-top:0.45rem; line-height:2.0;'>💾 <ruby>学籍番号<rt>がくせきばんごう</rt></ruby> <code>{sanitize_id(student_id)}</code> で<ruby>入力<rt>にゅうりょく</rt></ruby><ruby>内容<rt>ないよう</rt></ruby>を<ruby>自動<rt>じどう</rt></ruby><ruby>保存<rt>ほぞん</rt></ruby>します。</div>",
            unsafe_allow_html=True,
        )

st.divider()

# ==============================================================================
# 4つのセクション切り替えナビゲーション（ひらがなボタン＋上方ルビ案内）
# ==============================================================================
nav1, nav2, nav3, nav4 = st.columns(4)
with nav1:
    st.button(
        "① こうぎ・ワークシート",
        use_container_width=True,
        type="primary" if st.session_state.active_tab == "tab1" else "secondary",
        on_click=switch_tab,
        args=("tab1",),
    )
with nav2:
    st.button(
        "② かくにんテスト（10もん）",
        use_container_width=True,
        type="primary" if st.session_state.active_tab == "tab2" else "secondary",
        on_click=switch_tab,
        args=("tab2",),
    )
with nav3:
    st.button(
        "③ ふりかえり・ていしゅつ",
        use_container_width=True,
        type="primary" if st.session_state.active_tab == "tab3" else "secondary",
        on_click=switch_tab,
        args=("tab3",),
    )
with nav4:
    st.button(
        "④ やさしいにほんご ようごしゅう",
        use_container_width=True,
        type="primary" if st.session_state.active_tab == "tab4" else "secondary",
        on_click=switch_tab,
        args=("tab4",),
    )

st.write("")

# ==============================================================================
# ① 講義・ワークシート
# ==============================================================================
if st.session_state.active_tab == "tab1":
    st.markdown(
        "### 📖 ① <ruby>講義<rt>こうぎ</rt></ruby>・<ruby>演習<rt>えんしゅう</rt></ruby>ワークシート（90<ruby>分<rt>ふん</rt></ruby>）",
        unsafe_allow_html=True,
    )

    c_w1, c_w2 = st.columns(2)
    with c_w1:
        st.markdown(
            "**1. <ruby>童謡<rt>どうよう</rt></ruby>『ふるさと』の<ruby>情景<rt>じょうけい</rt></ruby>メモ（<ruby>必須<rt>ひっす</rt></ruby>）**",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<small><ruby>写真<rt>しゃしん</rt></ruby>を<ruby>見<rt>み</rt></ruby>て<ruby>感<rt>かん</rt></ruby>じた<ruby>日本<rt>にほん</rt></ruby>の<ruby>風景<rt>ふうけい</rt></ruby>や、<ruby>高齢者<rt>こうれいしゃ</rt></ruby>への<ruby>質問<rt>しつもん</rt></ruby>を<ruby>書<rt>か</rt></ruby>きましょう。</small>",
            unsafe_allow_html=True,
        )
        ensure_widget_state("ws_scene", "saved_ws_scene")
        st.text_area(
            "じょうけいめも",
            height=100,
            key="ws_scene",
            on_change=sync_back,
            args=("ws_scene", "saved_ws_scene"),
            label_visibility="collapsed",
        )

        st.markdown(
            "**2. <ruby>使用<rt>しよう</rt></ruby>する<ruby>楽器<rt>がっき</rt></ruby>と<ruby>配慮<rt>はいりょ</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）**",
            unsafe_allow_html=True,
        )
        ensure_widget_state("ws_instrument", "saved_ws_instrument")
        st.text_area(
            "がっきとはいりょ",
            height=90,
            key="ws_instrument",
            on_change=sync_back,
            args=("ws_instrument", "saved_ws_instrument"),
            label_visibility="collapsed",
        )

    with c_w2:
        st.markdown(
            "**3. リズム<ruby>体操<rt>たいそう</rt></ruby>の<ruby>安全<rt>あんぜん</rt></ruby>チェック（<ruby>複数<rt>ふくすう</rt></ruby><ruby>選択<rt>せんたく</rt></ruby>）**",
            unsafe_allow_html=True,
        )
        ensure_widget_state("ws_safety_checks", "saved_ws_safety_checks")
        st.multiselect(
            "あんぜんちぇっく",
            [
                "いすに すわって おこなう（てんとう よぼう）",
                "くるまいすの ブレーキ・そくていせっちを かくにん",
                "じぜんの バイタル・かつどうちゅうの こきゅうを かんさつ",
                "ひとりひとりの ペースに あわせて きゅうけいを とる",
            ],
            key="ws_safety_checks",
            on_change=sync_back,
            args=("ws_safety_checks", "saved_ws_safety_checks"),
            label_visibility="collapsed",
        )

        st.markdown(
            "**4. やさしい<ruby>日本語<rt>にほんご</rt></ruby>での<ruby>声<rt>こえ</rt></ruby>かけフレーズ（<ruby>必須<rt>ひっす</rt></ruby>）**",
            unsafe_allow_html=True,
        )
        ensure_widget_state("ws_voice", "saved_ws_voice")
        st.text_area(
            "こえかけふれーず",
            height=100,
            key="ws_voice",
            on_change=sync_back,
            args=("ws_voice", "saved_ws_voice"),
            label_visibility="collapsed",
        )

# ==============================================================================
# ② 確認テスト（10問）
# ==============================================================================
elif st.session_state.active_tab == "tab2":
    st.markdown(
        "### 📋 ② <ruby>確認<rt>かくにん</rt></ruby>テスト（<ruby>全<rt>ぜん</rt></ruby>10<ruby>問<rt>もん</rt></ruby>）",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='line-height:2.1;'>すべての<ruby>問題<rt>もんだい</rt></ruby>に<ruby>答<rt>こた</rt></ruby>えたら、<strong>「③ ふりかえり・ていしゅつ」</strong>へ<ruby>進<rt>すす</rt></ruby>んでください。</p>",
        unsafe_allow_html=True,
    )

    for q in QUESTIONS:
        options_html = "".join(
            f'<div class="opt-item"><strong>{opt["key"]}.</strong> {opt["html"]}</div>'
            for opt in q["options"]
        )
        st.markdown(
            f"""
            <div class="section-card">
                <strong>【{q['id']}】</strong> {q['question_html']}
                <div style="margin-top:0.5rem;">{options_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if q["type"] == "single":
            st.markdown(
                f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>1つ</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
                unsafe_allow_html=True,
            )
            w_key = f"ans_{q['id']}"
            s_key = f"saved_ans_{q['id']}"
            ensure_widget_state(w_key, s_key)
            st.radio(
                f"{q['id']}_radio",
                ["A", "B", "C", "D"],
                horizontal=True,
                key=w_key,
                on_change=sync_back,
                args=(w_key, s_key),
                label_visibility="collapsed",
            )
        else:
            st.markdown(
                f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>すべて</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
                unsafe_allow_html=True,
            )
            cols = st.columns(4)
            for c_idx, opt_key in enumerate(["A", "B", "C", "D"]):
                with cols[c_idx]:
                    w_key = f"ans_{q['id']}_{opt_key}"
                    s_key = f"saved_ans_{q['id']}_{opt_key}"
                    ensure_widget_state(w_key, s_key)
                    st.checkbox(
                        opt_key,
                        key=w_key,
                        on_change=sync_back,
                        args=(w_key, s_key),
                    )

# ==============================================================================
# ③ 振り返り問題・提出
# ==============================================================================
elif st.session_state.active_tab == "tab3":
    st.markdown(
        "### ✍️ ③ <ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>り<ruby>問題<rt>もんだい</rt></ruby>・<ruby>提出<rt>ていしゅつ</rt></ruby>",
        unsafe_allow_html=True,
    )

    st.markdown(
        "**1. <ruby>今日<rt>きょう</rt></ruby>の<ruby>演習<rt>えんしゅう</rt></ruby>で「よくできた点」や「<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>笑顔<rt>えがお</rt></ruby>を<ruby>引<rt>ひ</rt></ruby>き<ruby>出<rt>だ</rt></ruby>すコツ」（<ruby>必須<rt>ひっす</rt></ruby>）**",
        unsafe_allow_html=True,
    )
    ensure_widget_state("refl_good", "saved_refl_good")
    st.text_area(
        "ふりかえり1",
        height=100,
        key="refl_good",
        on_change=sync_back,
        args=("refl_good", "saved_refl_good"),
        label_visibility="collapsed",
    )

    st.markdown(
        "**2. <ruby>次回<rt>じかい</rt></ruby>（PDCAサイクル）に<ruby>向<rt>む</rt></ruby>けた<ruby>改善点<rt>かいぜんてん</rt></ruby>・<ruby>課題<rt>かだい</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）**",
        unsafe_allow_html=True,
    )
    ensure_widget_state("refl_next", "saved_refl_next")
    st.text_area(
        "ふりかえり2",
        height=100,
        key="refl_next",
        on_change=sync_back,
        args=("refl_next", "saved_refl_next"),
        label_visibility="collapsed",
    )

    st.divider()

    # 永続化ステートから全項目の未入力チェック
    missing_items = []
    if not class_name:
        missing_items.append("<ruby>クラス<rt>くらす</rt></ruby><ruby>名<rt>めい</rt></ruby>")
    if not st.session_state.get("saved_student_id", "").strip():
        missing_items.append("<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>")
    if not st.session_state.get("saved_student_name", "").strip():
        missing_items.append("<ruby>氏名<rt>しめい</rt></ruby>")

    ws_scene_val = st.session_state.get("saved_ws_scene", "").strip()
    ws_inst_val = st.session_state.get("saved_ws_instrument", "").strip()
    ws_voice_val = st.session_state.get("saved_ws_voice", "").strip()
    if not (ws_scene_val and ws_inst_val and ws_voice_val):
        missing_items.append("① ワークシート（<ruby>情景<rt>じょうけい</rt></ruby>メモ・<ruby>楽器<rt>がっき</rt></ruby>・<ruby>声<rt>こえ</rt></ruby>かけ）")

    unanswered_qs = []
    current_answers = {}
    for q in QUESTIONS:
        if q["type"] == "single":
            v = st.session_state.get(f"saved_ans_{q['id']}")
            current_answers[q["id"]] = [v] if v else []
        else:
            current_answers[q["id"]] = [
                k for k in ["A", "B", "C", "D"] if st.session_state.get(f"saved_ans_{q['id']}_{k}", False)
            ]
        if not current_answers[q["id"]]:
            unanswered_qs.append(q["id"])
    if unanswered_qs:
        missing_items.append(f"② <ruby>確認<rt>かくにん</rt></ruby>テスト<ruby>未解答<rt>みかいとう</rt></ruby>（{', '.join(unanswered_qs)}）")

    refl_good_val = st.session_state.get("saved_refl_good", "").strip()
    refl_next_val = st.session_state.get("saved_refl_next", "").strip()
    if not (refl_good_val and refl_next_val):
        missing_items.append("③ <ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>り<ruby>問題<rt>もんだい</rt></ruby>")

    if missing_items:
        bullets = "".join(f"<li>{item}</li>" for item in missing_items)
        st.markdown(
            f"""
            <div class="error-box">
                <strong>⚠️ <ruby>未入力<rt>みにゅうりょく</rt></ruby>の<ruby>項目<rt>こうもく</rt></ruby>があります（<ruby>赤枠<rt>あかわく</rt></ruby><ruby>警告<rt>けいこく</rt></ruby>）</strong>
                <p style="margin:0.3rem 0;">すべて<ruby>入力<rt>にゅうりょく</rt></ruby>すると、<ruby>提出用<rt>ていしゅつよう</rt></ruby>テキストとダウンロードボタンが<ruby>有効<rt>ゆうこう</rt></ruby>になります。</p>
                <ul style="margin:0.2rem 0 0 1.2rem;">{bullets}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        # 採点および提出用テキストの生成
        score = 0
        test_lines = []
        results_detail = []
        for q in QUESTIONS:
            u_ans = sorted(current_answers[q["id"]])
            c_ans = sorted(q["answer"])
            is_ok = u_ans == c_ans
            if is_ok:
                score += 10
            results_detail.append((q, u_ans, c_ans, is_ok))
            opt_map = {o["key"]: o["plain"] for o in q["options"]}
            chosen = " / ".join(f"{k}:{opt_map[k]}" for k in u_ans)
            test_lines.append(f"[{q['id']}] {'○ 正解' if is_ok else '× 不正解'} | 選択: {', '.join(u_ans)} ({chosen})")

        safety_list = st.session_state.get("saved_ws_safety_checks", [])
        report_lines = [
            "==================================================",
            "第8回 音楽的アクティビティ 演習・確認テスト提出",
            "==================================================",
            f"提出日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"クラス名: {class_name}",
            f"グループ番号: {st.session_state.get('saved_group_no', '個人ワーク')}",
            f"学籍番号: {st.session_state.get('saved_student_id', '').strip()}",
            f"氏名: {st.session_state.get('saved_student_name', '').strip()}",
            f"確認テストスコア: {score} / 100 点",
            "",
            "【1. ワークシート記録】",
            f"・『ふるさと』情景メモ: {ws_scene_val}",
            f"・使用楽器と配慮: {ws_inst_val}",
            f"・安全チェック: {', '.join(safety_list) if safety_list else '未選択'}",
            f"・やさしい日本語の声かけ: {ws_voice_val}",
            "",
            "【2. 確認テスト結果】",
            *test_lines,
            "",
            "【3. 振り返り】",
            f"・よくできた点/コツ: {refl_good_val}",
            f"・次回(PDCA)への改善点: {refl_next_val}",
            "==================================================",
        ]
        report_text = "\n".join(report_lines)

        st.markdown(
            f"""
            <div class="success-box">
                <h4 style="margin:0;">🎉 <ruby>提出<rt>ていしゅつ</rt></ruby><ruby>準備<rt>じゅんび</rt></ruby><ruby>完了<rt>かんりょう</rt></ruby>！（<ruby>確認<rt>かくにん</rt></ruby>テスト：{score} / 100 <ruby>点<rt>てん</rt></ruby>）</h4>
                <p style="margin:0.3rem 0 0 0;">
                    <ruby>下<rt>した</rt></ruby>のボタンからテキストをコピー、または TXT ダウンロードして Google Classroom に<ruby>提出<rt>ていしゅつ</rt></ruby>してください。
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        b1, b2, b3 = st.columns(3)
        with b1:
            escaped_js = json.dumps(report_text)
            components.html(
                f"""
                <button onclick="navigator.clipboard.writeText({escaped_js}).then(() => {{
                    this.innerText = '✅ コピーしました！';
                    this.style.backgroundColor = '#16a34a';
                }})" style="
                    width: 100%;
                    padding: 0.6rem 1rem;
                    background-color: #1d4ed8;
                    color: #ffffff;
                    border: none;
                    border-radius: 8px;
                    font-size: 0.95rem;
                    font-weight: 700;
                    cursor: pointer;
                ">📋 ていしゅつよう テキストを コピー</button>
                """,
                height=52,
            )
        with b2:
            safe_fn = sanitize_id(st.session_state.get("saved_student_id", "")) or "student"
            st.download_button(
                label="💾 TXTダウンロード",
                data=report_text.encode("utf-8"),
                file_name=f"session8_{safe_fn}.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with b3:
            st.link_button(
                label="🏫 Google Classroomを ひらく",
                url="https://classroom.google.com/",
                use_container_width=True,
            )

        st.markdown(
            "<p style='line-height:2.0;'><small>※ コピーできない<ruby>場合<rt>ばあい</rt></ruby>は、<ruby>下<rt>した</rt></ruby>の<ruby>枠<rt>わく</rt></ruby>の<ruby>右上<rt>みぎうえ</rt></ruby>にあるコピーアイコンからもコピーできます。</small></p>",
            unsafe_allow_html=True,
        )
        st.code(report_text, language=None)

        with st.expander("📖 かくにんテストの かいとう・かいせつ を みる"):
            for q, u_ans, c_ans, is_ok in results_detail:
                bg = "#f0fdf4" if is_ok else "#fef2f2"
                bd = "#16a34a" if is_ok else "#dc2626"
                mark = "⭕ <ruby>正解<rt>せいかい</rt></ruby>" if is_ok else "❌ <ruby>不正解<rt>ふせいかい</rt></ruby>"
                st.markdown(
                    f"""
                    <div style="background-color:{bg}; border-left:5px solid {bd}; padding:0.7rem 1rem; border-radius:6px; margin-bottom:0.5rem; line-height:2.15;">
                        <strong>{q['id']}：{mark}</strong>（あなたの<ruby>回答<rt>かいとう</rt></ruby>：{', '.join(u_ans)} ／ <ruby>正答<rt>せいとう</rt></ruby>：{', '.join(c_ans)}）<br>
                        {q['explanation_html']}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

# ==============================================================================
# ④ 留学生向け「やさしい日本語」用語集（キーワード検索機能付き）
# ==============================================================================
elif st.session_state.active_tab == "tab4":
    st.markdown(
        "### 📚 ④ <ruby>留学生<rt>りゅうがくせい</rt></ruby><ruby>向<rt>む</rt></ruby>け「やさしい<ruby>日本語<rt>にほんご</rt></ruby>」<ruby>用語集<rt>ようごしゅう</rt></ruby>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "**キーワード<ruby>検索<rt>けんさく</rt></ruby>**（<ruby>例<rt>れい</rt></ruby>：<code>ふるさと</code>、<code>バイタル</code>、<code>PDCA</code>）",
        unsafe_allow_html=True,
    )
    ensure_widget_state("glossary_kw", "saved_glossary_kw")
    kw = st.text_input(
        "ようごけんさく",
        placeholder="けんさくしたい ことば を にゅうりょく",
        key="glossary_kw",
        on_change=sync_back,
        args=("glossary_kw", "saved_glossary_kw"),
        label_visibility="collapsed",
    )

    filtered = [
        g for g in GLOSSARY
        if not kw.strip() or kw.strip().lower() in (g["keyword"] + g["term_html"] + g["easy_html"] + g["care_html"]).lower()
    ]

    if not filtered:
        st.info("あてはまる ことば が みつかりませんでした。")
    else:
        for g in filtered:
            st.markdown(
                f"""
                <div class="gloss-card">
                    <div style="font-size:1.1rem; font-weight:700; color:#0f766e;">📌 {g['term_html']}</div>
                    <div><strong>【やさしい<ruby>意味<rt>いみ</rt></ruby>】</strong> {g['easy_html']}</div>
                    <div><strong>【<ruby>介護<rt>かいご</rt></ruby><ruby>現場<rt>げんば</rt></ruby>のポイント】</strong> {g['care_html']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ==============================================================================
# 学籍番号キーでの自動保存実行
# ==============================================================================
save_all_visible_to_saved()
current_sid = st.session_state.get("saved_student_id", "")
if sanitize_id(current_sid):
    draft_data = {
        "class_choice": st.session_state.get("saved_class_choice"),
        "other_class": st.session_state.get("saved_other_class", ""),
        "group_no": st.session_state.get("saved_group_no", "個人ワーク"),
        "student_name": st.session_state.get("saved_student_name", ""),
        "ws_scene": st.session_state.get("saved_ws_scene", ""),
        "ws_instrument": st.session_state.get("saved_ws_instrument", ""),
        "ws_safety_checks": st.session_state.get("saved_ws_safety_checks", []),
        "ws_voice": st.session_state.get("saved_ws_voice", ""),
        "refl_good": st.session_state.get("saved_refl_good", ""),
        "refl_next": st.session_state.get("saved_refl_next", ""),
    }
    for q in QUESTIONS:
        if q["type"] == "single":
            draft_data[f"ans_{q['id']}"] = st.session_state.get(f"saved_ans_{q['id']}")
        else:
            for opt_k in ["A", "B", "C", "D"]:
                draft_data[f"ans_{q['id']}_{opt_k}"] = st.session_state.get(f"saved_ans_{q['id']}_{opt_k}", False)
    save_draft(current_sid, draft_data)
