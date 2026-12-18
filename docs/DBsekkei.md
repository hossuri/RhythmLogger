-----曲関連-----

songs(曲ごとのデータ)
song_id|song_title|artist|

charts(曲*難易度のデータ)
chart_id|song_id|difficulty|level|notes|max_score

-----ユーザー関連-----

users(基本情報)
user_id|user_name|email|created_at|updated_at|password_hash

results(結果保存)
results_id|user_id|chart_id|PERFECT|GREAT|GOOD|BAD|MISS|AP_score|AP_rate|FC_score|FC_rate|lamp|played_at







CREATE TABLE songs (
    song_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    song_title VARCHAR(255) NOT NULL,
    artist VARCHAR(255)
);

CREATE TABLE charts (
    chart_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    song_id INTEGER NOT NULL REFERENCES songs(song_id) ON DELETE CASCADE,
    difficulty VARCHAR(50) NOT NULL,
    level VARCHAR(5) NOT NULL,
    notes INTEGER NOT NULL,
    max_score INTEGER NOT NULL,
    UNIQUE (song_id, difficulty)
);

CREATE TABLE users (
    user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_name VARCHAR(100) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE results (
    results_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    chart_id INTEGER NOT NULL REFERENCES charts(chart_id) ON DELETE CASCADE,
    perfect INTEGER NOT NULL DEFAULT 0,
    great INTEGER NOT NULL DEFAULT 0,
    good INTEGER NOT NULL DEFAULT 0,
    bad INTEGER NOT NULL DEFAULT 0,
    miss INTEGER NOT NULL DEFAULT 0,
    ap_score INTEGER NOT NULL,
    ap_rate NUMERIC(6, 3) NOT NULL,
    fc_score INTEGER NOT NULL,
    fc_rate NUMERIC(6, 3) NOT NULL,
    lamp INTEGER NOT NULL,
    played_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);