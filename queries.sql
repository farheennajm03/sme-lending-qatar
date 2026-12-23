SELECT *
FROM approved_by_size
WHERE year = 2025
ORDER BY approved_qar_bn DESC;

--How much did approved SME loans grow each year?--
SELECT
    a.year,
    a.approved_qar_bn AS this_year,
    b.approved_qar_bn AS last_year,
    ROUND((a.approved_qar_bn - b.approved_qar_bn) / b.approved_qar_bn * 100, 1) AS growth_pct
FROM approved_total a
JOIN approved_total b ON a.year = b.year + 1;

---Which company sizes grew the most in 2025?---
SELECT
    a.size,
    a.approved_qar_bn AS this_year,
    b.approved_qar_bn AS last_year,
    ROUND((a.approved_qar_bn - b.approved_qar_bn) / b.approved_qar_bn * 100, 1) AS growth_pct
FROM approved_by_size a
JOIN approved_by_size b
    ON a.size = b.size
    AND a.year = b.year + 1
WHERE a.year = 2025
ORDER BY growth_pct DESC;

-- Micro businesses: share of borrowers vs share of approved money--
SELECT
    c.year,
    c.share_pct AS pct_of_companies,
    m.share_pct AS pct_of_money,
    c.share_pct - m.share_pct AS gap
FROM client_size_mix c
JOIN approved_share m
    ON c.year = m.year
    AND c.size = m.size
WHERE c.size = 'Micro'
ORDER BY c.year;

-- How much of SME lending do the top 3 banks hold?--
SELECT ROUND(SUM(share_pct), 1) AS top3_share
FROM bank_share
WHERE bank IN ('QDB', 'QNB', 'Ahli Bank');

-- How did the reasons for borrowing change from 2023 to 2025?--
SELECT
    a.purpose,
    b.share_pct AS pct_2023,
    a.share_pct AS pct_2025,
    a.share_pct - b.share_pct AS change
FROM purpose a
JOIN purpose b
    ON a.purpose = b.purpose
WHERE a.year = 2025
    AND b.year = 2023
ORDER BY change DESC;
---- Note:2025 Importing Goods is not labelled in the report; set to 0 because the other categories sum to 100.--