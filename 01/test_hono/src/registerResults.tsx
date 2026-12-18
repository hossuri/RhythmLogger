import { db } from "./db";
import * as hinagata from "./hinagata"

export async function insertResultsBulk(register: hinagata.ResultRegisterRequest){

    const queryResult = await db.query<{ idx: string}>(
        `
        WITH input_data AS (
        SELECT * 
        FROM jsonb_to_recordset($2::jsonb) WITH ORDINALITY AS t(
            song_title text,
            difficulty text,
            perfect int,
            great int,
            good int,
            bad int,
            miss int,
            ap_score int,
            ap_rate numeric,
            fc_score int,
            fc_rate numeric,
            lamp text,
            idx bigint 
        )  
        ),
        inserted AS (
            INSERT INTO results (
                user_id, chart_id,
                perfect, great, good, bad, miss,
                ap_score, ap_rate, fc_score, fc_rate, lamp
            )
            SELECT
                $1, c.chart_id,
                i."PERFECT", i."GREAT", i."GOOD", i."BAD", i."MISS",
                i."APScore", i."APRate", i."FCScore", i."FCRate", i.lamp
            FROM input_data i
            INNER JOIN songs s ON s.song_title = i."songTitle"
            INNER JOIN charts c ON c.song_id = s.song_id AND c.difficulty = i.difficulty
            RETURNING c.chart_id
        )
        SELECT i.idx
        FROM input_data i
        INNER JOIN songs s ON s.song_title = i."songTitle"
        INNER JOIN charts c ON c.song_id = s.song_id AND c.difficulty = i.difficulty;
        `,
        [
            register.userId,
            JSON.stringify(register.results),
        ]    
    );

    return queryResult;
}