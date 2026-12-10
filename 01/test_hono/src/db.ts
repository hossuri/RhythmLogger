import { Pool } from "pg";

export const db = new Pool({
    host: "localhost",
    port: 5432,
    database: "rythmlogger",
    user: "postgres",
    password: "1234"
})