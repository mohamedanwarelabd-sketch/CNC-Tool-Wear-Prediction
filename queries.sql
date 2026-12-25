-- Count cleaned records
SELECT COUNT(*) AS total_rows
FROM cnc_data;

-- Average flank wear by depth of cut
SELECT Depth_of_cut, AVG(Flank_wear) AS average_wear
FROM cnc_data
GROUP BY Depth_of_cut
ORDER BY Depth_of_cut;

-- Wear statistics by feed rate at depth 1 mm
SELECT Feed_rate,
       COUNT(*) AS trials,
       AVG(Flank_wear) AS average_wear,
       MIN(Flank_wear) AS min_wear,
       MAX(Flank_wear) AS max_wear
FROM cnc_data
WHERE Depth_of_cut = 1
GROUP BY Feed_rate
ORDER BY Feed_rate;

-- Validate average wear
SELECT COUNT(*) AS total_rows,
       AVG(Flank_wear) AS average_wear
FROM cnc_data;