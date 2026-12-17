import re
from datetime import datetime
import streamlit as st

st.set_page_config(
    page_title="第8回 確認テスト（音楽的アクティビティ）",
    page_icon="🎵",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# 強制ライトモード＆高コントラスト配色＆ルビ表示最適化CSS
st.markdown(
    """
    <style>
    :root {
        color-scheme: light !important;
    }
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .stApp {
        background-color: #ffffff !important;
        color: #0f172a !important;
    }
    [data-testid="stSidebar"] {
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }
    .stTextInput input, .stSelectbox div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1px solid #94a3b8 !important;
    }
    /* ラジオボタン・チェックボックスのラベル文字色を確実に濃紺に固定 */
    .stRadio label, .stRadio label p, .stRadio div[role="radiogroup"] label,
    .stCheckbox label, .stCheckbox label p,
    .stMarkdown p, .stMarkdown li, .stMarkdown ol, h1, h2, h3, h4 {
        color: #0f172a !important;
    }
    .stRadio div[role="radiogroup"] > label,
    .stCheckbox > label {
        background-color: #f8fafc !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        padding: 0.4rem 0.75rem !important;
        margin-right: 0.4rem !important;
        color: #0f172a !important;
    }
    /* ダウンロードボタン・一般ボタンの視認性確保 */
    .stDownloadButton > button {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1.5px solid #2563eb !important;
        font-weight: 600 !important;
    }
    .stDownloadButton > button:hover {
        background-color: #eff6ff !important;
        color: #1e3a8a !important;
    }
    /* コードブロック（提出用テキスト枠） */
    [data-testid="stCode"], pre, code {
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }
    [data-testid="stExpander"] {
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
    }
    [data-testid="stExpander"] summary, [data-testid="stExpander"] summary p {
        color: #0f172a !important;
        font-weight: 600 !important;
    }
    .title-box {
        background: linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%);
        border: 1px solid #bfdbfe;
        border-left: 6px solid #2563eb;
        border-radius: 10px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1.2rem;
        line-height: 2.25;
        color: #0f172a !important;
    }
    .q-card {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-left: 5px solid #0284c7;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-top: 1.2rem;
        margin-bottom: 0.5rem;
        line-height: 2.25;
        font-size: 1.03rem;
        color: #0f172a !important;
    }
    .opt-list {
        margin-top: 0.6rem;
        padding-left: 0.2rem;
        line-height: 2.25;
    }
    .opt-item {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 0.45rem 0.8rem;
        margin-bottom: 0.4rem;
        color: #0f172a !important;
    }
    .guide-box {
        background-color: #f0fdf4;
        border: 1px solid #86efac;
        border-left: 5px solid #16a34a;
        border-radius: 8px;
        padding: 1rem 1.2rem;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
        line-height: 2.25;
        color: #0f172a !important;
    }
    .guide-box-blue {
        background-color: #eff6ff;
        border: 1px solid #93c5fd;
        border-left: 5px solid #2563eb;
        border-radius: 8px;
        padding: 1rem 1.2rem;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
        line-height: 2.25;
        color: #0f172a !important;
    }
    .guide-box-blue li, .guide-box-blue strong, .guide-box-blue code {
        color: #0f172a !important;
    }
    .result-ok {
        background-color: #f0fdf4;
        border-left: 5px solid #16a34a;
        padding: 0.7rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
        line-height: 2.2;
        color: #0f172a !important;
    }
    .result-ng {
        background-color: #fef2f2;
        border-left: 5px solid #dc2626;
        padding: 0.7rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
        line-height: 2.2;
        color: #0f172a !important;
    }
    ruby {
        ruby-position: over;
    }
    ruby rt {
        font-size: 0.62em;
        color: #334155 !important;
        font-weight: normal;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 問題データ（全漢字に正しい音読み・訓読みで <ruby> を付与）
# ==============================================================================
QUESTIONS = [
    {
        "id": "Q1",
        "type": "single",
        "question_html": (
            "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>ケアにおける"
            "「<ruby>音楽的<rt>おんがくてき</rt></ruby>アクティビティ"
            "（<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>歌<rt>うた</rt></ruby>の"
            "<ruby>合唱<rt>がっしょう</rt></ruby>や<ruby>音楽<rt>おんがく</rt></ruby>"
            "<ruby>鑑賞<rt>かんしょう</rt></ruby>）」の<ruby>主<rt>おも</rt></ruby>な"
            "<ruby>目的<rt>もくてき</rt></ruby>・<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "高齢者ケアにおける「音楽的アクティビティ（懐かしい歌の合唱や音楽鑑賞）」の主な目的・効果として、最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>最新<rt>さいしん</rt></ruby>の<ruby>流行曲<rt>りゅうこうきょく</rt></ruby>を<ruby>正確<rt>せいかく</rt></ruby>に<ruby>暗記<rt>あんき</rt></ruby>してもらい、<ruby>歌唱力<rt>かしょうりょく</rt></ruby>を<ruby>厳<rt>きび</rt></ruby>しく<ruby>採点<rt>さいてん</rt></ruby>する。",
                "plain": "最新の流行曲を正確に暗記してもらい、歌唱力を厳しく採点する。",
            },
            {
                "key": "B",
                "html": "<ruby>記憶<rt>きおく</rt></ruby>を<ruby>呼<rt>よ</rt></ruby>び<ruby>覚<rt>さ</rt></ruby>まし、<ruby>心<rt>こころ</rt></ruby>を<ruby>落<rt>お</rt></ruby>ち<ruby>着<rt>つ</rt></ruby>かせて<ruby>情緒<rt>じょうちょ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>や<ruby>気分<rt>きぶん</rt></ruby><ruby>転換<rt>てんかん</rt></ruby>を<ruby>図<rt>はか</rt></ruby>る。",
                "plain": "記憶を呼び覚まし、心を落ち着かせて情緒の安定や気分転換を図る。",
            },
            {
                "key": "C",
                "html": "<ruby>全員<rt>ぜんいん</rt></ruby>に<ruby>立<rt>た</rt></ruby>ったまま<ruby>激<rt>はげ</rt></ruby>しいダンスをしてもらい、<ruby>筋力<rt>きんりょく</rt></ruby>を<ruby>限界<rt>げんかい</rt></ruby>まで<ruby>鍛<rt>きた</rt></ruby>える。",
                "plain": "全員に立ったまま激しいダンスをしてもらい、筋力を限界まで鍛える。",
            },
            {
                "key": "D",
                "html": "<ruby>会話<rt>かいわ</rt></ruby>を<ruby>一切<rt>いっさい</rt></ruby><ruby>禁止<rt>きんし</rt></ruby>し、<ruby>静<rt>しず</rt></ruby>かに<ruby>楽譜<rt>がくふ</rt></ruby>を<ruby>読<rt>よ</rt></ruby>む<ruby>訓練<rt>くんれん</rt></ruby>だけを<ruby>行<rt>おこな</rt></ruby>う。",
                "plain": "会話を一切禁止し、静かに楽譜を読む訓練だけを行う。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>歌<rt>うた</rt></ruby>は<ruby>記憶<rt>きおく</rt></ruby>を<ruby>呼<rt>よ</rt></ruby>び<ruby>覚<rt>さ</rt></ruby>まし、<ruby>心<rt>こころ</rt></ruby>を<ruby>落<rt>お</rt></ruby>ち<ruby>着<rt>つ</rt></ruby>かせて<ruby>情緒<rt>じょうちょ</rt></ruby>を<ruby>安定<rt>あんてい</rt></ruby>させます。",
    },
    {
        "id": "Q2",
        "type": "single",
        "question_html": (
            "<ruby>日本<rt>にほん</rt></ruby>の<ruby>代表的<rt>だいひょうてき</rt></ruby>な"
            "<ruby>童謡<rt>どうよう</rt></ruby>・<ruby>唱歌<rt>しょうか</rt></ruby>（『ふるさと』など）を"
            "<ruby>視聴<rt>しちょう</rt></ruby>・<ruby>歌唱<rt>かしょう</rt></ruby>する<ruby>際<rt>さい</rt></ruby>、"
            "<ruby>歌<rt>うた</rt></ruby>の<ruby>持<rt>も</rt></ruby>つ<ruby>情緒<rt>じょうちょ</rt></ruby>を"
            "<ruby>理解<rt>りかい</rt></ruby>するために<ruby>有効<rt>ゆうこう</rt></ruby>な<ruby>工夫<rt>くふう</rt></ruby>はどれですか？"
        ),
        "question_plain": "日本の代表的な童謡・唱歌（『ふるさと』など）を視聴・歌唱する際、歌の持つ情緒を理解するために有効な工夫はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>歌詞<rt>かし</rt></ruby>の<ruby>意味<rt>いみ</rt></ruby>は<ruby>説明<rt>せつめい</rt></ruby>せず、<ruby>速<rt>はや</rt></ruby>いテンポで1<ruby>回<rt>かい</rt></ruby>だけ<ruby>流<rt>なが</rt></ruby>して<ruby>終<rt>お</rt></ruby>わる。",
                "plain": "歌詞の意味は説明せず、速いテンポで1回だけ流して終わる。",
            },
            {
                "key": "B",
                "html": "<ruby>歌詞<rt>かし</rt></ruby>の<ruby>背景<rt>はいけい</rt></ruby>にある<ruby>日本<rt>にほん</rt></ruby>の<ruby>情景<rt>じょうけい</rt></ruby>（<ruby>山<rt>やま</rt></ruby>や<ruby>川<rt>かわ</rt></ruby>、<ruby>季節<rt>きせつ</rt></ruby>の<ruby>風景<rt>ふうけい</rt></ruby>など）を<ruby>写真<rt>しゃしん</rt></ruby>やイラストで<ruby>補足<rt>ほそく</rt></ruby>する。",
                "plain": "歌詞の背景にある日本の情景（山や川、季節の風景など）を写真やイラストで補足する。",
            },
            {
                "key": "C",
                "html": "<ruby>難<rt>むずか</rt></ruby>しい<ruby>音楽<rt>おんがく</rt></ruby><ruby>理論<rt>りろん</rt></ruby>や<ruby>作曲家<rt>さっきょくか</rt></ruby>の<ruby>年表<rt>ねんぴょう</rt></ruby>だけを<ruby>文字<rt>もじ</rt></ruby>で<ruby>配<rt>くば</rt></ruby>る。",
                "plain": "難しい音楽理論や作曲家の年表だけを文字で配る。",
            },
            {
                "key": "D",
                "html": "<ruby>歌詞<rt>かし</rt></ruby>をすべて<ruby>数字<rt>すうじ</rt></ruby>に<ruby>置<rt>お</rt></ruby>き<ruby>換<rt>か</rt></ruby>えて<ruby>歌<rt>うた</rt></ruby>う。",
                "plain": "歌詞をすべて数字に置き換えて歌う。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>歌詞<rt>かし</rt></ruby>の<ruby>背景<rt>はいけい</rt></ruby>にある<ruby>日本<rt>にほん</rt></ruby>の<ruby>情景<rt>じょうけい</rt></ruby>を<ruby>写真<rt>しゃしん</rt></ruby>で<ruby>補足<rt>ほそく</rt></ruby>することで、<ruby>歌<rt>うた</rt></ruby>の<ruby>情緒<rt>じょうちょ</rt></ruby>が<ruby>伝<rt>つた</rt></ruby>わりやすくなります。",
    },
    {
        "id": "Q3",
        "type": "multi",
        "question_html": (
            "<ruby>音楽<rt>おんがく</rt></ruby>にあわせた<ruby>体操<rt>たいそう</rt></ruby>"
            "（<ruby>手作<rt>てづく</rt></ruby>り<ruby>楽器<rt>がっき</rt></ruby>やタンバリンを<ruby>使<rt>つか</rt></ruby>った"
            "リズム<ruby>体操<rt>たいそう</rt></ruby>など）の<ruby>特徴<rt>とくちょう</rt></ruby>・<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>当<rt>あ</rt></ruby>てはまるものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "音楽にあわせた体操（手作り楽器やタンバリンを使ったリズム体操など）の特徴・効果として、当てはまるものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>曲<rt>きょく</rt></ruby>を<ruby>口<rt>くち</rt></ruby>ずさみながら<ruby>体<rt>からだ</rt></ruby>を<ruby>動<rt>うご</rt></ruby>かし、<ruby>心<rt>こころ</rt></ruby>と<ruby>体<rt>からだ</rt></ruby>の<ruby>両方<rt>りょうほう</rt></ruby>に<ruby>刺激<rt>しげき</rt></ruby>が<ruby>与<rt>あた</rt></ruby>えられる。",
                "plain": "懐かしい曲を口ずさみながら体を動かし、心と体の両方に刺激が与えられる。",
            },
            {
                "key": "B",
                "html": "<ruby>他<rt>ほか</rt></ruby>の<ruby>人<rt>ひと</rt></ruby>との<ruby>交流<rt>こうりゅう</rt></ruby>や<ruby>笑顔<rt>えがお</rt></ruby>が<ruby>生<rt>う</rt></ruby>まれ、<ruby>気分<rt>きぶん</rt></ruby><ruby>転換<rt>てんかん</rt></ruby>や<ruby>生活<rt>せいかつ</rt></ruby>の<ruby>質<rt>しつ</rt></ruby>（QOL）<ruby>向上<rt>こうじょう</rt></ruby>につながる。",
                "plain": "他の人との交流や笑顔が生まれ、気分転換や生活の質（QOL）向上につながる。",
            },
            {
                "key": "C",
                "html": "<ruby>聴覚<rt>ちょうかく</rt></ruby>を<ruby>完全<rt>かんぜん</rt></ruby>に<ruby>遮断<rt>しゃだん</rt></ruby>して<ruby>無音<rt>むおん</rt></ruby>で<ruby>行<rt>おこな</rt></ruby>うため、<ruby>安心感<rt>あんしんかん</rt></ruby>がある。",
                "plain": "聴覚を完全に遮断して無音で行うため、安心感がある。",
            },
            {
                "key": "D",
                "html": "<ruby>バランス感覚<rt>ばらんすかんかく</rt></ruby>や<ruby>集中力<rt>しゅうちゅうりょく</rt></ruby>を<ruby>楽<rt>たの</rt></ruby>しく<ruby>刺激<rt>しげき</rt></ruby>できる。",
                "plain": "バランス感覚や集中力を楽しく刺激できる。",
            },
        ],
        "answer": ["A", "B", "D"],
        "explanation_html": "<ruby>音楽<rt>おんがく</rt></ruby>にあわせた<ruby>体操<rt>たいそう</rt></ruby>は、<ruby>心<rt>こころ</rt></ruby>と<ruby>体<rt>からだ</rt></ruby>の<ruby>両方<rt>りょうほう</rt></ruby>に<ruby>刺激<rt>しげき</rt></ruby>を<ruby>与<rt>あた</rt></ruby>え、バランスや<ruby>集中力<rt>しゅうちゅうりょく</rt></ruby>、<ruby>交流<rt>こうりゅう</rt></ruby>を<ruby>促<rt>うなが</rt></ruby>します。",
    },
    {
        "id": "Q4",
        "type": "single",
        "question_html": (
            "<ruby>転倒<rt>てんとう</rt></ruby>リスクがある<ruby>高齢者<rt>こうれいしゃ</rt></ruby>や"
            "<ruby>体力<rt>たいりょく</rt></ruby>に<ruby>個人差<rt>こじんさ</rt></ruby>がある<ruby>方<rt>かた</rt></ruby>が"
            "リズム<ruby>体操<rt>たいそう</rt></ruby>に<ruby>参加<rt>さんか</rt></ruby>する<ruby>際<rt>さい</rt></ruby>、"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>な<ruby>安全<rt>あんぜん</rt></ruby><ruby>配慮<rt>はいりょ</rt></ruby>はどれですか？"
        ),
        "question_plain": "転倒リスクがある高齢者や体力に個人差がある方がリズム体操に参加する際、最も適切な安全配慮はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>全員<rt>ぜんいん</rt></ruby>に<ruby>立<rt>た</rt></ruby>って<ruby>大<rt>おお</rt></ruby>きくジャンプしてもらい、<ruby>運動量<rt>うんどうりょう</rt></ruby>を<ruby>増<rt>ふ</rt></ruby>やす。",
                "plain": "全員に立って大きくジャンプしてもらい、運動量を増やす。",
            },
            {
                "key": "B",
                "html": "<ruby>疲<rt>つか</rt></ruby>れている<ruby>人<rt>ひと</rt></ruby>がいても<ruby>休憩<rt>きゅうけい</rt></ruby>せず、<ruby>最後<rt>さいご</rt></ruby>まで<ruby>同<rt>おな</rt></ruby>じ<ruby>速<rt>はや</rt></ruby>さで<ruby>続<rt>つづ</rt></ruby>ける。",
                "plain": "疲れている人がいても休憩せず、最後まで同じ速さで続ける。",
            },
            {
                "key": "C",
                "html": "<ruby>椅子<rt>いす</rt></ruby>に<ruby>座<rt>すわ</rt></ruby>ったまま<ruby>実施<rt>じっし</rt></ruby>し、ひとり<ruby>一人<rt>ひとり</rt></ruby>の<ruby>身体<rt>しんたい</rt></ruby><ruby>能力<rt>のうりょく</rt></ruby>や<ruby>疲労度<rt>ひろうど</rt></ruby>にあわせてペースを<ruby>調整<rt>ちょうせい</rt></ruby>する。",
                "plain": "椅子に座ったまま実施し、ひとり一人の身体能力や疲労度にあわせてペースを調整する。",
            },
            {
                "key": "D",
                "html": "タンバリンを<ruby>遠<rt>とお</rt></ruby>くへ<ruby>投<rt>な</rt></ruby>げて、<ruby>走<rt>はし</rt></ruby>って<ruby>拾<rt>ひろ</rt></ruby>いに<ruby>行<rt>い</rt></ruby>くゲームにする。",
                "plain": "タンバリンを遠くへ投げて、走って拾いに行くゲームにする。",
            },
        ],
        "answer": ["C"],
        "explanation_html": "<ruby>椅子<rt>いす</rt></ruby>に<ruby>座<rt>すわ</rt></ruby>ったまま<ruby>行<rt>おこな</rt></ruby>うことで<ruby>転倒<rt>てんとう</rt></ruby>リスクを<ruby>減<rt>へ</rt></ruby>らし、ひとり<ruby>一人<rt>ひとり</rt></ruby>のペースにあわせて<ruby>無理<rt>むり</rt></ruby>なく<ruby>実施<rt>じっし</rt></ruby>します。",
    },
    {
        "id": "Q5",
        "type": "single",
        "question_html": (
            "<ruby>認知症<rt>にんちしょう</rt></ruby>の<ruby>方<rt>かた</rt></ruby>を<ruby>対象<rt>たいしょう</rt></ruby>に"
            "<ruby>音楽療法<rt>おんがくりょうほう</rt></ruby>や<ruby>合唱<rt>がっしょう</rt></ruby>を"
            "<ruby>行<rt>おこな</rt></ruby>う<ruby>際<rt>さい</rt></ruby>、<ruby>支援者<rt>しえんしゃ</rt></ruby>が"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>大切<rt>たいせつ</rt></ruby>にすべき<ruby>姿勢<rt>しせい</rt></ruby>はどれですか？"
        ),
        "question_plain": "認知症の方を対象に音楽療法や合唱を行う際、支援者が最も大切にすべき姿勢はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>歌詞<rt>かし</rt></ruby>やリズムを<ruby>間違<rt>まちが</rt></ruby>えたら、その<ruby>場<rt>ば</rt></ruby>で<ruby>止<rt>と</rt></ruby>めて「<ruby>違<rt>ちが</rt></ruby>います」と<ruby>訂正<rt>ていせい</rt></ruby>する。",
                "plain": "歌詞やリズムを間違えたら、その場で止めて「違います」と訂正する。",
            },
            {
                "key": "B",
                "html": "<ruby>正確<rt>せいかく</rt></ruby>さや<ruby>上手<rt>じょうず</rt></ruby>さよりも<ruby>楽<rt>たの</rt></ruby>しさを<ruby>優先<rt>ゆうせん</rt></ruby>し、<ruby>慣<rt>な</rt></ruby>れ<ruby>親<rt>した</rt></ruby>しんだ<ruby>曲<rt>きょく</rt></ruby>で<ruby>安心感<rt>あんしんかん</rt></ruby>や<ruby>成功<rt>せいこう</rt></ruby><ruby>体験<rt>たいけん</rt></ruby>を<ruby>引<rt>ひ</rt></ruby>き<ruby>出<rt>だ</rt></ruby>す。",
                "plain": "正確さや上手さよりも楽しさを優先し、慣れ親しんだ曲で安心感や成功体験を引き出す。",
            },
            {
                "key": "C",
                "html": "<ruby>複雑<rt>ふくざつ</rt></ruby>な<ruby>新<rt>あたら</rt></ruby>しい<ruby>曲<rt>きょく</rt></ruby>ばかりを<ruby>選<rt>えら</rt></ruby>び、<ruby>覚<rt>おぼ</rt></ruby>えられるまで<ruby>練習<rt>れんしゅう</rt></ruby>させる。",
                "plain": "複雑な新しい曲ばかりを選び、覚えられるまで練習させる。",
            },
            {
                "key": "D",
                "html": "1<ruby>時間<rt>じかん</rt></ruby><ruby>以上<rt>いじょう</rt></ruby><ruby>休<rt>やす</rt></ruby>みなく<ruby>連続<rt>れんぞく</rt></ruby>で<ruby>歌<rt>うた</rt></ruby>い<ruby>続<rt>つづ</rt></ruby>けさせる。",
                "plain": "1時間以上休みなく連続で歌い続けさせる。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>正確<rt>せいかく</rt></ruby>さより<ruby>楽<rt>たの</rt></ruby>しさを<ruby>優先<rt>ゆうせん</rt></ruby>し、<ruby>間違<rt>まちが</rt></ruby>いを<ruby>指摘<rt>してき</rt></ruby>せず<ruby>肯定的<rt>こうていてき</rt></ruby>に<ruby>声<rt>こえ</rt></ruby>かけすることが<ruby>重要<rt>じゅうよう</rt></ruby>です。",
    },
    {
        "id": "Q6",
        "type": "multi",
        "question_html": (
            "<ruby>手作<rt>てづく</rt></ruby>り<ruby>楽器<rt>がっき</rt></ruby>やタンバリンを<ruby>使<rt>つか</rt></ruby>った"
            "<ruby>活動<rt>かつどう</rt></ruby>を<ruby>進<rt>すす</rt></ruby>める<ruby>際<rt>さい</rt></ruby>、"
            "<ruby>利用者<rt>りようしゃ</rt></ruby>に<ruby>伝<rt>つた</rt></ruby>わりやすい"
            "「やさしい<ruby>日本語<rt>にほんご</rt></ruby>」と<ruby>進行<rt>しんこう</rt></ruby>のコツとして"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "手作り楽器やタンバリンを使った活動を進める際、利用者に伝わりやすい「やさしい日本語」と進行のコツとして適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>短<rt>みじか</rt></ruby>く<ruby>具体的<rt>ぐたいてき</rt></ruby>なフレーズで、1つの<ruby>文<rt>ぶん</rt></ruby>で1つの<ruby>指示<rt>しじ</rt></ruby>を<ruby>伝<rt>つた</rt></ruby>える。",
                "plain": "短く具体的なフレーズで、1つの文で1つの指示を伝える。",
            },
            {
                "key": "B",
                "html": "<ruby>笑顔<rt>えがお</rt></ruby>でリズムの<ruby>手本<rt>てほん</rt></ruby>を<ruby>見<rt>み</rt></ruby>せながら、みんなで<ruby>一緒<rt>いっしょ</rt></ruby>に<ruby>鳴<rt>な</rt></ruby>らす。",
                "plain": "笑顔でリズムの手本を見せながら、みんなで一緒に鳴らす。",
            },
            {
                "key": "C",
                "html": "<ruby>専門<rt>せんもん</rt></ruby><ruby>用語<rt>ようご</rt></ruby>をたくさん<ruby>使<rt>つか</rt></ruby>い、<ruby>早口<rt>はやくち</rt></ruby>で<ruby>長<rt>なが</rt></ruby>く<ruby>説明<rt>せつめい</rt></ruby>する。",
                "plain": "専門用語をたくさん使い、早口で長く説明する。",
            },
            {
                "key": "D",
                "html": "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>の<ruby>耳<rt>みみ</rt></ruby>に<ruby>届<rt>とど</rt></ruby>きやすい<ruby>声<rt>こえ</rt></ruby>の<ruby>高<rt>たか</rt></ruby>さ・ゆっくりとしたスピードで<ruby>話<rt>はな</rt></ruby>す。",
                "plain": "高齢者の耳に届きやすい声の高さ・ゆっくりとしたスピードで話す。",
            },
        ],
        "answer": ["A", "B", "D"],
        "explanation_html": "<ruby>短<rt>みじか</rt></ruby>く<ruby>具体的<rt>ぐたいてき</rt></ruby>な「やさしい<ruby>日本語<rt>にほんご</rt></ruby>」、<ruby>手本<rt>てほん</rt></ruby>、<ruby>聞<rt>き</rt></ruby>き<ruby>取<rt>と</rt></ruby>りやすい<ruby>声<rt>こえ</rt></ruby>とスピードが<ruby>基本<rt>きほん</rt></ruby>です。",
    },
    {
        "id": "Q7",
        "type": "single",
        "question_html": (
            "<ruby>心疾患<rt>しんしっかん</rt></ruby>などの<ruby>疾患<rt>しっかん</rt></ruby>がある"
            "<ruby>利用者<rt>りようしゃ</rt></ruby>が<ruby>音楽<rt>おんがく</rt></ruby>にあわせた"
            "<ruby>体操<rt>たいそう</rt></ruby>に<ruby>参加<rt>さんか</rt></ruby>する<ruby>場合<rt>ばあい</rt></ruby>、"
            "<ruby>看護師<rt>かんごし</rt></ruby>や<ruby>介護職<rt>かいごしょく</rt></ruby>の"
            "<ruby>安全<rt>あんぜん</rt></ruby><ruby>確認<rt>かくにん</rt></ruby>として"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "心疾患などの疾患がある利用者が音楽にあわせた体操に参加する場合、看護師や介護職の安全確認として最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>事前<rt>じぜん</rt></ruby>に<ruby>血圧<rt>けつあつ</rt></ruby>や<ruby>脈拍<rt>みゃくはく</rt></ruby>を<ruby>確認<rt>かくにん</rt></ruby>し、<ruby>活動中<rt>かつどうちゅう</rt></ruby>も<ruby>呼吸<rt>こきゅう</rt></ruby>や<ruby>表情<rt>ひょうじょう</rt></ruby>を<ruby>観察<rt>かんさつ</rt></ruby>して<ruby>異常<rt>いじょう</rt></ruby>があれば<ruby>休憩<rt>きゅうけい</rt></ruby>を<ruby>促<rt>うなが</rt></ruby>す。",
                "plain": "事前に血圧や脈拍を確認し、活動中も呼吸や表情を観察して異常があれば休憩を促す。",
            },
            {
                "key": "B",
                "html": "<ruby>体調<rt>たいちょう</rt></ruby>の<ruby>確認<rt>かくにん</rt></ruby>は<ruby>不要<rt>ふよう</rt></ruby>なので、すぐ<ruby>激<rt>はげ</rt></ruby>しい<ruby>運動<rt>うんどう</rt></ruby>を<ruby>始<rt>はじ</rt></ruby>める。",
                "plain": "体調の確認は不要なので、すぐ激しい運動を始める。",
            },
            {
                "key": "C",
                "html": "<ruby>息<rt>いき</rt></ruby>が<ruby>苦<rt>くる</rt></ruby>しそうでも、1<ruby>曲<rt>きょく</rt></ruby><ruby>終<rt>お</rt></ruby>わるまで<ruby>我慢<rt>がまん</rt></ruby>させる。",
                "plain": "息が苦しそうでも、1曲終わるまで我慢させる。",
            },
            {
                "key": "D",
                "html": "<ruby>介護職<rt>かいごしょく</rt></ruby>1<ruby>人<rt>ひとり</rt></ruby>だけで<ruby>全員<rt>ぜんいん</rt></ruby>を<ruby>見守<rt>みまも</rt></ruby>り、<ruby>医療職<rt>いりょうしょく</rt></ruby>とは<ruby>連携<rt>れんけい</rt></ruby>しない。",
                "plain": "介護職1人だけで全員を見守り、医療職とは連携しない。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>事前<rt>じぜん</rt></ruby>のバイタル<ruby>確認<rt>かくにん</rt></ruby>と、<ruby>活動中<rt>かつどうちゅう</rt></ruby>の<ruby>呼吸<rt>こきゅう</rt></ruby>・<ruby>表情<rt>ひょうじょう</rt></ruby>の<ruby>観察<rt>かんさつ</rt></ruby>が<ruby>安全<rt>あんぜん</rt></ruby>な<ruby>実施<rt>じっし</rt></ruby>に<ruby>不可欠<rt>ふかけつ</rt></ruby>です。",
    },
    {
        "id": "Q8",
        "type": "single",
        "question_html": (
            "<ruby>音楽的<rt>おんがくてき</rt></ruby>アクティビティを<ruby>実施<rt>じっし</rt></ruby>した<ruby>後<rt>あと</rt></ruby>の"
            "<ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>り（PDCAサイクル）として、<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "音楽的アクティビティを実施した後の振り返り（PDCAサイクル）として、最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>実施<rt>じっし</rt></ruby>して<ruby>終<rt>お</rt></ruby>わりにして、<ruby>記録<rt>きろく</rt></ruby>や<ruby>評価<rt>ひょうか</rt></ruby>は<ruby>一切<rt>いっさい</rt></ruby><ruby>行<rt>おこな</rt></ruby>わない。",
                "plain": "実施して終わりにして、記録や評価は一切行わない。",
            },
            {
                "key": "B",
                "html": "<ruby>合唱<rt>がっしょう</rt></ruby>で<ruby>笑顔<rt>えがお</rt></ruby>が<ruby>多<rt>おお</rt></ruby>く<ruby>見<rt>み</rt></ruby>られた<ruby>曲<rt>きょく</rt></ruby>を<ruby>記録<rt>きろく</rt></ruby>し、<ruby>次回<rt>じかい</rt></ruby><ruby>以降<rt>いこう</rt></ruby>も<ruby>取<rt>と</rt></ruby>り<ruby>入<rt>い</rt></ruby>れるなど<ruby>計画<rt>けいかく</rt></ruby>を<ruby>見直<rt>みなお</rt></ruby>す。",
                "plain": "合唱で笑顔が多く見られた曲を記録し、次回以降も取り入れるなど計画を見直す。",
            },
            {
                "key": "C",
                "html": "<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>反応<rt>はんのう</rt></ruby>が<ruby>悪<rt>わる</rt></ruby>かった<ruby>曲<rt>きょく</rt></ruby>でも、<ruby>次回<rt>じかい</rt></ruby>もまったく<ruby>同<rt>おな</rt></ruby>じ<ruby>内容<rt>ないよう</rt></ruby>で<ruby>繰<rt>く</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>す。",
                "plain": "利用者の反応が悪かった曲でも、次回もまったく同じ内容で繰り返す。",
            },
            {
                "key": "D",
                "html": "<ruby>職員<rt>しょくいん</rt></ruby>の<ruby>好<rt>す</rt></ruby>きな<ruby>曲<rt>きょく</rt></ruby>だけを<ruby>選<rt>えら</rt></ruby>び、<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>興味<rt>きょうみ</rt></ruby>は<ruby>無視<rt>むし</rt></ruby>する。",
                "plain": "職員の好きな曲だけを<ruby>選<rt>えら</rt></ruby>び、利用者の興味は無視する。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>笑顔<rt>えがお</rt></ruby>が<ruby>多<rt>おお</rt></ruby>く<ruby>見<rt>み</rt></ruby>られた<ruby>曲<rt>きょく</rt></ruby>を<ruby>次回<rt>じかい</rt></ruby><ruby>以降<rt>いこう</rt></ruby>にも<ruby>取<rt>と</rt></ruby>り<ruby>入<rt>い</rt></ruby>れるなど、<ruby>評価<rt>ひょうか</rt></ruby>と<ruby>改善<rt>かいぜん</rt></ruby>を<ruby>繰<rt>く</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>します。",
    },
    {
        "id": "Q9",
        "type": "single",
        "question_html": (
            "<ruby>手作<rt>てづく</rt></ruby>り<ruby>楽器<rt>がっき</rt></ruby>を<ruby>作<rt>つく</rt></ruby>って"
            "<ruby>演奏<rt>えんそう</rt></ruby>する<ruby>活動<rt>かつどう</rt></ruby>のように、"
            "<ruby>手先<rt>てさき</rt></ruby>を<ruby>使<rt>つか</rt></ruby>うことと"
            "<ruby>音楽<rt>おんがく</rt></ruby>を<ruby>組<rt>く</rt></ruby>み<ruby>合<rt>あ</rt></ruby>わせると、"
            "どのような<ruby>良<rt>よ</rt></ruby>い<ruby>点<rt>てん</rt></ruby>がありますか？"
        ),
        "question_plain": "手作り楽器を作って演奏する活動のように、手先を使うことと音楽を組み合わせると、どのような良い点がありますか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>指先<rt>ゆびさき</rt></ruby>の<ruby>刺激<rt>しげき</rt></ruby>・<ruby>達成感<rt>たっせいかん</rt></ruby>と、<ruby>音楽<rt>おんがく</rt></ruby>による<ruby>情緒<rt>じょうちょ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>や<ruby>交流<rt>こうりゅう</rt></ruby>を<ruby>同時<rt>どうじ</rt></ruby>に<ruby>得<rt>え</rt></ruby>られる。",
                "plain": "指先の刺激・達成感と、音楽による情緒の安定や交流を同時に得られる。",
            },
            {
                "key": "B",
                "html": "<ruby>他人<rt>たにん</rt></ruby>と<ruby>会話<rt>かいわ</rt></ruby>する<ruby>機会<rt>きかい</rt></ruby>を<ruby>完全<rt>かんぜん</rt></ruby>になくすことができる。",
                "plain": "他人と会話する機会を完全になくすことができる。",
            },
            {
                "key": "C",
                "html": "<ruby>脳<rt>のう</rt></ruby>への<ruby>刺激<rt>しげき</rt></ruby>を<ruby>減<rt>へ</rt></ruby>らし、<ruby>無表情<rt>むひょうじょう</rt></ruby>にすることができる。",
                "plain": "脳への刺激を減らし、無表情にすることができる。",
            },
            {
                "key": "D",
                "html": "<ruby>道具<rt>どうぐ</rt></ruby>の<ruby>準備<rt>じゅんび</rt></ruby>が<ruby>不要<rt>ふよう</rt></ruby>になり、<ruby>計画<rt>けいかく</rt></ruby>も<ruby>不要<rt>ふよう</rt></ruby>になる。",
                "plain": "道具の準備が不要になり、計画も不要になる。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>手先<rt>てさき</rt></ruby>の<ruby>運動<rt>うんどう</rt></ruby>による<ruby>脳<rt>のう</rt></ruby>への<ruby>刺激<rt>しげき</rt></ruby>・<ruby>達成感<rt>たっせいかん</rt></ruby>と、<ruby>音楽<rt>おんがく</rt></ruby>による<ruby>癒<rt>いや</rt></ruby>しや<ruby>交流<rt>こうりゅう</rt></ruby>が<ruby>同時<rt>どうじ</rt></ruby>に<ruby>得<rt>え</rt></ruby>られます。",
    },
    {
        "id": "Q10",
        "type": "multi",
        "question_html": (
            "<ruby>車椅子<rt>くるまいす</rt></ruby>を<ruby>使用<rt>しよう</rt></ruby>している"
            "<ruby>利用者<rt>りようしゃ</rt></ruby>が<ruby>音楽<rt>おんがく</rt></ruby>リズム<ruby>体操<rt>たいそう</rt></ruby>に"
            "<ruby>参加<rt>さんか</rt></ruby>する<ruby>際<rt>さい</rt></ruby>、<ruby>安全<rt>あんぜん</rt></ruby><ruby>管理<rt>かんり</rt></ruby>として"
            "<ruby>必<rt>かなら</rt></ruby>ず<ruby>確認<rt>かくにん</rt></ruby>すべきものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "車椅子を使用している利用者が音楽リズム体操に参加する際、安全管理として必ず確認すべきものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>左右<rt>さゆう</rt></ruby>の<ruby>駐車<rt>ちゅうしゃ</rt></ruby>ブレーキがしっかりロックされていること。",
                "plain": "左右の駐車ブレーキがしっかりロックされていること。",
            },
            {
                "key": "B",
                "html": "フットサポートを<ruby>跳<rt>は</rt></ruby>ね<ruby>上<rt>あ</rt></ruby>げ、<ruby>両足<rt>りょうあし</rt></ruby>の<ruby>裏<rt>うら</rt></ruby>が<ruby>床<rt>ゆか</rt></ruby>についていること（<ruby>足底接地<rt>そくていせっち</rt></ruby>）。",
                "plain": "フットサポートを跳ね上げ、両足の裏が床についていること（足底接地）。",
            },
            {
                "key": "C",
                "html": "<ruby>複数名<rt>ふくすうめい</rt></ruby>のスタッフで<ruby>見守<rt>みまも</rt></ruby>れる<ruby>配置<rt>はいち</rt></ruby>になっていること。",
                "plain": "複数名のスタッフで見守れる配置になっていること。",
            },
            {
                "key": "D",
                "html": "<ruby>物<rt>もの</rt></ruby>が<ruby>落<rt>お</rt></ruby>ちたら<ruby>利用者<rt>りようしゃ</rt></ruby><ruby>自身<rt>じしん</rt></ruby>に<ruby>急<rt>きゅう</rt></ruby>いで<ruby>立<rt>た</rt></ruby>ち<ruby>上<rt>あ</rt></ruby>がって<ruby>拾<rt>ひろ</rt></ruby>ってもらうこと。",
                "plain": "物が落ちたら利用者自身に急いで立ち上がって拾ってもらうこと。",
            },
        ],
        "answer": ["A", "B", "C"],
        "explanation_html": "<ruby>車椅子<rt>くるまいす</rt></ruby><ruby>静止時<rt>せいしじ</rt></ruby>のブレーキ・<ruby>足底接地<rt>そくていせっち</rt></ruby>・<ruby>複数名<rt>ふくすうめい</rt></ruby><ruby>見守<rt>みまも</rt></ruby>りが<ruby>安全<rt>あんぜん</rt></ruby>の<ruby>基本<rt>きほん</rt></ruby>です（<ruby>物拾<rt>ものひろ</rt></ruby>いはスタッフが<ruby>代行<rt>だいこう</rt></ruby>します）。",
    },
]

# ==============================================================================
# タイトル＆案内
# ==============================================================================
st.markdown(
    """
    <div class="title-box">
        <h2 style="margin:0;">🎵 <ruby>第<rt>だい</rt></ruby>8<ruby>回<rt>かい</rt></ruby> <ruby>確認<rt>かくにん</rt></ruby>テスト（<ruby>音楽的<rt>おんがくてき</rt></ruby>アクティビティ）</h2>
        <p style="margin:0.4rem 0 0 0;">
            すべての<ruby>問題<rt>もんだい</rt></ruby>に<ruby>答<rt>こた</rt></ruby>えて、Google Classroom（グーグル・クラスルーム）に
            <ruby>提出<rt>ていしゅつ</rt></ruby>しましょう。
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 学生情報入力
# ==============================================================================
st.markdown(
    "### 👤 <ruby>学生<rt>がくせい</rt></ruby><ruby>情報<rt>じょうほう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("**<ruby>クラス<rt>くらす</rt></ruby>**", unsafe_allow_html=True)
    class_choice = st.radio(
        "くらす",
        ["26A", "26B", "そのほか"],
        horizontal=True,
        label_visibility="collapsed",
    )
    other_class = ""
    if class_choice == "そのほか":
        other_class = st.text_input("くらすめい を にゅうりょく", placeholder="例：26C")
    class_name = other_class.strip() if class_choice == "そのほか" else class_choice

with col2:
    st.markdown("**<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>**", unsafe_allow_html=True)
    student_id = st.text_input(
        "がくせきばんごう",
        placeholder="例：260001",
        label_visibility="collapsed",
    )

st.markdown("**ニックネーム（または<ruby>氏名<rt>しめい</rt></ruby>）**", unsafe_allow_html=True)
nickname = st.text_input(
    "にっくねーむ",
    placeholder="例：ミン",
    label_visibility="collapsed",
)

st.divider()

# ==============================================================================
# 問題表示＆回答入力（全漢字 <ruby> 表示）
# ==============================================================================
st.markdown(
    "### 📋 <ruby>問題<rt>もんだい</rt></ruby>（<ruby>全<rt>ぜん</rt></ruby>10<ruby>問<rt>もん</rt></ruby>）",
    unsafe_allow_html=True,
)

user_answers = {}

for q in QUESTIONS:
    options_html = "".join(
        f'<div class="opt-item"><strong>{opt["key"]}.</strong> {opt["html"]}</div>'
        for opt in q["options"]
    )
    st.markdown(
        f"""
        <div class="q-card">
            <strong>【{q['id']}】</strong> {q['question_html']}
            <div class="opt-list">{options_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if q["type"] == "single":
        st.markdown(
            f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>1つ</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
            unsafe_allow_html=True,
        )
        ans = st.radio(
            f"{q['id']} の こたえ",
            ["A", "B", "C", "D"],
            horizontal=True,
            index=None,
            key=f"ans_{q['id']}",
            label_visibility="collapsed",
        )
        user_answers[q["id"]] = [ans] if ans else []
    else:
        st.markdown(
            f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>すべて</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
            unsafe_allow_html=True,
        )
        cols = st.columns(4)
        selected = []
        for c_idx, opt_key in enumerate(["A", "B", "C", "D"]):
            with cols[c_idx]:
                if st.checkbox(opt_key, key=f"ans_{q['id']}_{opt_key}"):
                    selected.append(opt_key)
        user_answers[q["id"]] = selected

st.divider()

# ==============================================================================
# 採点＆提出テキスト生成
# ==============================================================================
submit_btn = st.button("かいとう を けってい して ていしゅつよう テキスト を つくる", type="primary", use_container_width=True)

if submit_btn:
    missing_fields = []
    if not class_name:
        missing_fields.append("クラス")
    if not student_id.strip():
        missing_fields.append("学籍番号")
    if not nickname.strip():
        missing_fields.append("ニックネーム")

    unanswered = [q["id"] for q in QUESTIONS if not user_answers[q["id"]]]

    if missing_fields:
        st.error("がくせい じょうほう（くらす・がくせきばんごう・にっくねーむ）を すべて にゅうりょく してください。")
    elif unanswered:
        st.warning(f"まだ こたえていない もんだいが あります：{', '.join(unanswered)}")
    else:
        score = 0
        lines = [
            "==========================================",
            "第8回 確認テスト（音楽的アクティビティ）提出結果",
            "==========================================",
            f"提出日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"クラス: {class_name}",
            f"学籍番号: {student_id.strip()}",
            f"ニックネーム: {nickname.strip()}",
            "",
        ]

        results_detail = []
        for q in QUESTIONS:
            u_ans = sorted(user_answers[q["id"]])
            c_ans = sorted(q["answer"])
            is_ok = u_ans == c_ans
            if is_ok:
                score += 10
            results_detail.append((q, u_ans, c_ans, is_ok))

            opt_map = {o["key"]: o["plain"] for o in q["options"]}
            chosen_texts = " / ".join(f"{k}:{opt_map[k]}" for k in u_ans)
            lines.append(f"[{q['id']}] {'○ 正解' if is_ok else '× 不正解'} | 選択: {', '.join(u_ans)} ({chosen_texts})")

        lines.insert(7, f"合計スコア: {score} / 100 点")
        lines.append("==========================================")
        report_text = "\n".join(lines)

        st.session_state["last_report_text"] = report_text
        st.session_state["last_score"] = score
        st.session_state["last_results"] = results_detail

if "last_report_text" in st.session_state:
    score = st.session_state["last_score"]
    report_text = st.session_state["last_report_text"]
    results_detail = st.session_state["last_results"]

    st.markdown(
        f"""
        <div class="guide-box">
            <h3 style="margin:0;">🎉 <ruby>採点<rt>さいてん</rt></ruby><ruby>結果<rt>けっか</rt></ruby>：{score} / 100 <ruby>点<rt>てん</rt></ruby></h3>
            <p style="margin:0.3rem 0 0 0;">
                <ruby>下<rt>した</rt></ruby>の<strong><ruby>方法<rt>ほうほう</rt></ruby>①</strong>または<strong><ruby>方法<rt>ほうほう</rt></ruby>②</strong>で、
                Google Classroom に<ruby>提出<rt>ていしゅつ</rt></ruby>してください。
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------------------------
    # 提出方法①：テキストをコピーして提出
    # --------------------------------------------------------------------------
    st.markdown(
        "#### 📋 <ruby>方法<rt>ほうほう</rt></ruby>①：テキストをコピーして<ruby>提出<rt>ていしゅつ</rt></ruby>する",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='line-height:2.1;'>"
        "<ruby>右上<rt>みぎうえ</rt></ruby>の「📋 コピー」ボタンを<ruby>押<rt>お</rt></ruby>して、"
        "Google Classroom の<ruby>課題<rt>かだい</rt></ruby><ruby>画面<rt>がめん</rt></ruby>（コメントやドキュメント）に"
        "<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>けてください。"
        "</p>",
        unsafe_allow_html=True,
    )
    st.code(report_text, language=None)

    # --------------------------------------------------------------------------
    # 提出方法②：テキストファイルをデバイス内・Googleドライブに保存して提出
    # --------------------------------------------------------------------------
    st.markdown(
        "#### 💾 <ruby>方法<rt>ほうほう</rt></ruby>②：テキストファイル（.txt）を<ruby>保存<rt>ほぞん</rt></ruby>して<ruby>提出<rt>ていしゅつ</rt></ruby>する",
        unsafe_allow_html=True,
    )
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", student_id.strip()) or "student"
    filename = f"session8_test_{safe_id}.txt"

    st.download_button(
        label="テキストファイル (.txt) を ダウンロード",
        data=report_text.encode("utf-8"),
        file_name=filename,
        mime="text/plain",
        use_container_width=True,
    )

    st.markdown(
        """
        <div class="guide-box-blue">
            <strong>📱 <ruby>端末<rt>たんまつ</rt></ruby>（スマホ・PC）や Google ドライブへの<ruby>保存<rt>ほぞん</rt></ruby>・<ruby>提出<rt>ていしゅつ</rt></ruby><ruby>手順<rt>てじゅん</rt></ruby></strong>
            <ol style="margin-top:0.4rem; margin-bottom:0;">
                <li><ruby>上<rt>うえ</rt></ruby>のダウンロードボタンを<ruby>押<rt>お</rt></ruby>して、<code>.txt</code> ファイルを<ruby>端末<rt>たんまつ</rt></ruby>に<ruby>保存<rt>ほぞん</rt></ruby>します。</li>
                <li>Google ドライブに<ruby>保存<rt>ほぞん</rt></ruby>したい<ruby>場合<rt>ばあい</rt></ruby>は、<ruby>保存<rt>ほぞん</rt></ruby>したファイルから「<ruby>共有<rt>きょうゆう</rt></ruby>」→「ドライブに<ruby>保存<rt>ほぞん</rt></ruby>」を<ruby>選<rt>えら</rt></ruby>びます。</li>
                <li>Google Classroom の<ruby>課題<rt>かだい</rt></ruby>「＋<ruby>追加<rt>ついか</rt></ruby>または<ruby>作成<rt>さくせい</rt></ruby>」から「ファイル」または「Google ドライブ」を<ruby>選<rt>えら</rt></ruby>んで<ruby>添付<rt>てんぷ</rt></ruby>し、「<ruby>提出<rt>ていしゅつ</rt></ruby>」を<ruby>押<rt>お</rt></ruby>します。</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------------------------
    # 各問の解説（全漢字ルビ付き）
    # --------------------------------------------------------------------------
    with st.expander("📖 かいとう と かいせつ を みる"):
        for q, u_ans, c_ans, is_ok in results_detail:
            css_cls = "result-ok" if is_ok else "result-ng"
            mark = "⭕ <ruby>正解<rt>せいかい</rt></ruby>" if is_ok else "❌ <ruby>不正解<rt>ふせいかい</rt></ruby>"
            st.markdown(
                f"""
                <div class="{css_cls}">
                    <strong>{q['id']}：{mark}</strong>（あなたの<ruby>回答<rt>かいとう</rt></ruby>：{', '.join(u_ans)} ／ <ruby>正答<rt>せいとう</rt></ruby>：{', '.join(c_ans)}）<br>
                    {q['explanation_html']}
                </div>
                """,
                unsafe_allow_html=True,
            )
