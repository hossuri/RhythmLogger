-----曲関連-----

games(ゲームごとのデータ)
game_id|game_title

songs(曲ごとのデータ)
song_id|game_id|song_title|artist|

charts(曲*難易度のデータ)
chart_id|song_id|difficulty|level|notes|max_score

lamps(曲ごとのランプのデータ)
lamp_id|game_id|lamp_name|lamp_order

-----ユーザー関連-----

users(基本情報)
user_id|user_name|email|created_at|updated_at|password_hash

results(結果保存)
results_id|user_id|chart_id|play_mode|judgement_json||APScore|APRate|FCScore|FCRate|lamp|played_at