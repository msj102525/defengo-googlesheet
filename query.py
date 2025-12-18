TOP5_SQL = """
SELECT *
FROM (
  SELECT
    dup.user_id,
    DATE(dup.created_date + INTERVAL 9 HOUR) AS play_date,
    MAX(dpr.wave_number + 1) AS max_wave,
    ROW_NUMBER() OVER (
      PARTITION BY dup.user_id, DATE(dup.created_date + INTERVAL 9 HOUR)
      ORDER BY MAX(dpr.wave_number) DESC
    ) AS rn
  FROM defengo_play_record dpr
  JOIN defengo_user_play dup
    ON dpr.play_id = dup.id
  WHERE dup.user_id = %s
    AND DATE(dup.created_date + INTERVAL 9 HOUR)
        BETWEEN %s AND %s
  GROUP BY
    dup.user_id,
    dpr.play_id,
    DATE(dup.created_date + INTERVAL 9 HOUR)
) t
WHERE t.rn <= 5
ORDER BY t.play_date, t.rn;
"""
