PRAGMA foreign_keys = ON;
BEGIN TRANSACTION;

-- ============================================================================
-- 1. AIRPORTS (Additional cities beyond WAW, NDR, TTU, TNG, CMN)
-- Existing IDs if demo ran first:
-- 1: Warsaw (WAW), 2: Nador (NDR), 3: Tetouan (TTU), 4: Tangier (TNG), 5: Casablanca (CMN)
-- ============================================================================
INSERT OR IGNORE INTO airports (city_name, airport_code) VALUES
    ('London', 'LHR'),
    ('Paris', 'CDG'),
    ('Madrid', 'MAD'),
    ('Barcelona', 'BCN'),
    ('Rome', 'FCO'),
    ('Milan', 'MXP'),
    ('Berlin', 'BER'),
    ('Frankfurt', 'FRA'),
    ('Munich', 'MUC'),
    ('Amsterdam', 'AMS'),
    ('Brussels', 'BRU'),
    ('Vienna', 'VIE'),
    ('Zurich', 'ZRH'),
    ('Geneva', 'GVA'),
    ('Lisbon', 'LIS'),
    ('Porto', 'OPO'),
    ('Marrakech', 'RAK'),
    ('Rabat', 'RBA'),
    ('Agadir', 'AGA'),
    ('Fes', 'FEZ'),
    ('Oujda', 'OUD'),
    ('Dakhla', 'VIL'),
    ('Istanbul', 'IST'),
    ('Dubai', 'DXB'),
    ('Doha', 'DOH'),
    ('New York', 'JFK'),
    ('Chicago', 'ORD'),
    ('Toronto', 'YYZ'),
    ('Stockholm', 'ARN'),
    ('Oslo', 'OSL'),
    ('Copenhagen', 'CPH'),
    ('Dublin', 'DUB'),
    ('Athens', 'ATH'),
    ('Prague', 'PRG'),
    ('Budapest', 'BUD'),
    ('Krakow', 'KRK'),
    ('Gdansk', 'GDN'),
    ('Wroclaw', 'WRO'),
    ('Malaga', 'AGP'),
    ('Alicante', 'ALC');

-- ============================================================================
-- 2. USERS (Mock Basic and Admin accounts)
-- ============================================================================
INSERT OR IGNORE INTO users (email, password_hash, rank, created_at) VALUES
    ('karim.benali@example.com', 'scrypt:32768:8:1$mockhash01$1111111111111111111111111111111111111111111111111111111111111111', 'Basic', '2026-01-10 08:15:00'),
    ('salma.elidrissi@example.com', 'scrypt:32768:8:1$mockhash02$2222222222222222222222222222222222222222222222222222222222222222', 'Basic', '2026-01-12 10:22:00'),
    ('anna.kowalska@example.com', 'scrypt:32768:8:1$mockhash03$3333333333333333333333333333333333333333333333333333333333333333', 'Basic', '2026-01-15 14:05:00'),
    ('piotr.nowak@example.com', 'scrypt:32768:8:1$mockhash04$4444444444444444444444444444444444444444444444444444444444444444', 'Basic', '2026-01-18 09:40:00'),
    ('youssef.tazi@example.com', 'scrypt:32768:8:1$mockhash05$5555555555555555555555555555555555555555555555555555555555555555', 'Basic', '2026-01-20 17:30:00'),
    ('nadia.mansouri@example.com', 'scrypt:32768:8:1$mockhash06$6666666666666666666666666666666666666666666666666666666666666666', 'Basic', '2026-01-22 11:12:00'),
    ('lukasz.zielinski@example.com', 'scrypt:32768:8:1$mockhash07$7777777777777777777777777777777777777777777777777777777777777777', 'Basic', '2026-01-25 16:45:00'),
    ('katarzyna.wojcik@example.com', 'scrypt:32768:8:1$mockhash08$8888888888888888888888888888888888888888888888888888888888888888', 'Basic', '2026-01-28 12:00:00'),
    ('mehdi.alami@example.com', 'scrypt:32768:8:1$mockhash09$9999999999999999999999999999999999999999999999999999999999999999', 'Basic', '2026-02-01 07:50:00'),
    ('fatima.zahra.b@example.com', 'scrypt:32768:8:1$mockhash10$aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'Basic', '2026-02-03 19:18:00'),
    ('marta.kaminska@example.com', 'scrypt:32768:8:1$mockhash11$bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'Basic', '2026-02-05 13:27:00'),
    ('tomasz.lewandowski@example.com', 'scrypt:32768:8:1$mockhash12$cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc', 'Basic', '2026-02-07 15:10:00'),
    ('omar.chraibi@example.com', 'scrypt:32768:8:1$mockhash13$dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd', 'Basic', '2026-02-09 18:05:00'),
    ('zineb.fassi@example.com', 'scrypt:32768:8:1$mockhash14$eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', 'Basic', '2026-02-11 09:33:00'),
    ('jakub.dabrowski@example.com', 'scrypt:32768:8:1$mockhash15$ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff', 'Basic', '2026-02-14 11:48:00'),
    ('magdalena.kozlowska@example.com', 'scrypt:32768:8:1$mockhash16$1212121212121212121212121212121212121212121212121212121212121212', 'Basic', '2026-02-16 08:55:00'),
    ('amine.ouali@example.com', 'scrypt:32768:8:1$mockhash17$3434343434343434343434343434343434343434343434343434343434343434', 'Basic', '2026-02-18 14:20:00'),
    ('hajar.bennani@example.com', 'scrypt:32768:8:1$mockhash18$5656565656565656565656565656565656565656565656565656565656565656', 'Basic', '2026-02-20 16:02:00'),
    ('michal.jankowski@example.com', 'scrypt:32768:8:1$mockhash19$7878787878787878787878787878787878787878787878787878787878787878', 'Basic', '2026-02-22 10:19:00'),
    ('agnieszka.mazur@example.com', 'scrypt:32768:8:1$mockhash20$9090909090909090909090909090909090909090909090909090909090909090', 'Basic', '2026-02-24 12:41:00'),
    ('bilal.kettani@example.com', 'scrypt:32768:8:1$mockhash21$abababababababababababababababababababababababababababababababab', 'Basic', '2026-02-26 15:54:00'),
    ('sara.laroui@example.com', 'scrypt:32768:8:1$mockhash22$cdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcd', 'Basic', '2026-02-28 17:11:00'),
    ('pawel.krawczyk@example.com', 'scrypt:32768:8:1$mockhash23$efefefefefefefefefefefefefefefefefefefefefefefefefefefefefef', 'Basic', '2026-03-02 08:08:00'),
    ('natalia.piotrowska@example.com', 'scrypt:32768:8:1$mockhash24$1928374655647382910a1b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4e5f60', 'Basic', '2026-03-04 13:37:00'),
    ('anass.berrada@example.com', 'scrypt:32768:8:1$mockhash25$0f1e2d3c4b5a69788796a5b4c3d2e1f00f1e2d3c4b5a69788796a5b4c3d2e1f0', 'Basic', '2026-03-06 11:25:00'),
    ('yasmine.tahiri@example.com', 'scrypt:32768:8:1$mockhash26$a1b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4e5f60718293a4b5c6d7e8f90', 'Basic', '2026-03-08 14:50:00'),
    ('bartosz.grabowski@example.com', 'scrypt:32768:8:1$mockhash27$11223344556677889900aabbccddeeff11223344556677889900aabbccddeeff', 'Basic', '2026-03-10 09:14:00'),
    ('zofia.nowakowska@example.com', 'scrypt:32768:8:1$mockhash28$ffeeddccbbaa00998877665544332211ffeeddccbbaa00998877665544332211', 'Basic', '2026-03-12 16:28:00'),
    ('rachid.sefrioui@example.com', 'scrypt:32768:8:1$mockhash29$2468135790246813579024681357902468135790246813579024681357902468', 'Basic', '2026-03-14 10:02:00'),
    ('imane.filali@example.com', 'scrypt:32768:8:1$mockhash30$1357924680135792468013579246801357924680135792468013579246801357', 'Basic', '2026-03-16 18:44:00'),
    ('ops.lead1@rifair.com', 'scrypt:32768:8:1$adminhash01$aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa1111', 'admin', '2026-01-02 07:00:00'),
    ('ops.lead2@rifair.com', 'scrypt:32768:8:1$adminhash02$bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb2222', 'admin', '2026-01-03 07:30:00'),
    ('fleet.manager@rifair.com', 'scrypt:32768:8:1$adminhash03$cccccccccccccccccccccccccccccccccccccccccccccccccccccccc3333', 'admin', '2026-01-04 08:00:00'),
    ('support.supervisor@rifair.com', 'scrypt:32768:8:1$adminhash04$dddddddddddddddddddddddddddddddddddddddddddddddddddddddd4444', 'admin', '2026-01-05 08:30:00'),
    ('route.planner@rifair.com', 'scrypt:32768:8:1$adminhash05$eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee5555', 'admin', '2026-01-06 09:00:00');

-- ============================================================================
-- 3. AIRWAYS (Using airport_code subqueries so IDs always resolve cleanly)
-- Note: (1, 3, 'TEWA001235') is already seeded in creat_airways_table().
-- ============================================================================
INSERT OR IGNORE INTO airways (origin_id, destination_id, airway_id)
SELECT o.id, d.id, v.airway_id
FROM (
    SELECT 'TTU' AS orig, 'WAW' AS dest, 'WATE001236' AS airway_id UNION ALL
    SELECT 'WAW', 'NDR', 'NDWA001237' UNION ALL
    SELECT 'NDR', 'WAW', 'WAND001238' UNION ALL
    SELECT 'WAW', 'TNG', 'TNWA001239' UNION ALL
    SELECT 'TNG', 'WAW', 'WATN001240' UNION ALL
    SELECT 'WAW', 'CMN', 'CMWA001241' UNION ALL
    SELECT 'CMN', 'WAW', 'WACM001242' UNION ALL
    SELECT 'WAW', 'RAK', 'RKWA001243' UNION ALL
    SELECT 'RAK', 'WAW', 'WARK001244' UNION ALL
    SELECT 'WAW', 'LHR', 'LHWA001245' UNION ALL
    SELECT 'LHR', 'WAW', 'WALH001246' UNION ALL
    SELECT 'WAW', 'CDG', 'CDWA001247' UNION ALL
    SELECT 'CDG', 'WAW', 'WACD001248' UNION ALL
    SELECT 'WAW', 'MAD', 'MDWA001249' UNION ALL
    SELECT 'MAD', 'WAW', 'WAMD001250' UNION ALL
    SELECT 'WAW', 'BCN', 'BCWA001251' UNION ALL
    SELECT 'BCN', 'WAW', 'WABC001252' UNION ALL
    SELECT 'WAW', 'FCO', 'FCWA001253' UNION ALL
    SELECT 'FCO', 'WAW', 'WAFC001254' UNION ALL
    SELECT 'WAW', 'AMS', 'AMWA001255' UNION ALL
    SELECT 'AMS', 'WAW', 'WAAM001256' UNION ALL
    SELECT 'WAW', 'FRA', 'FRWA001257' UNION ALL
    SELECT 'FRA', 'WAW', 'WAFR001258' UNION ALL
    SELECT 'WAW', 'IST', 'ISWA001259' UNION ALL
    SELECT 'IST', 'WAW', 'WAIS001260' UNION ALL
    SELECT 'WAW', 'DXB', 'DXWA001261' UNION ALL
    SELECT 'DXB', 'WAW', 'WADX001262' UNION ALL
    SELECT 'CMN', 'LHR', 'LHCM001263' UNION ALL
    SELECT 'LHR', 'CMN', 'CMLH001264' UNION ALL
    SELECT 'CMN', 'CDG', 'CDCM001265' UNION ALL
    SELECT 'CDG', 'CMN', 'CMCD001266' UNION ALL
    SELECT 'CMN', 'MAD', 'MDCM001267' UNION ALL
    SELECT 'MAD', 'CMN', 'CMMD001268' UNION ALL
    SELECT 'CMN', 'BCN', 'BCCM001269' UNION ALL
    SELECT 'BCN', 'CMN', 'CMBC001270' UNION ALL
    SELECT 'CMN', 'FCO', 'FCCM001271' UNION ALL
    SELECT 'FCO', 'CMN', 'CMFC001272' UNION ALL
    SELECT 'CMN', 'AMS', 'AMCM001273' UNION ALL
    SELECT 'AMS', 'CMN', 'CMAM001274' UNION ALL
    SELECT 'CMN', 'IST', 'ISCM001275' UNION ALL
    SELECT 'IST', 'CMN', 'CMIS001276' UNION ALL
    SELECT 'TNG', 'MAD', 'MDTN001277' UNION ALL
    SELECT 'MAD', 'TNG', 'TNMD001278' UNION ALL
    SELECT 'TNG', 'CDG', 'CDTN001279' UNION ALL
    SELECT 'CDG', 'TNG', 'TNCD001280' UNION ALL
    SELECT 'NDR', 'MAD', 'MDND001281' UNION ALL
    SELECT 'MAD', 'NDR', 'NDMD001282' UNION ALL
    SELECT 'NDR', 'BCN', 'BCND001283' UNION ALL
    SELECT 'BCN', 'NDR', 'NDBC001284' UNION ALL
    SELECT 'TTU', 'MAD', 'MDTE001285' UNION ALL
    SELECT 'MAD', 'TTU', 'TEMD001286' UNION ALL
    SELECT 'RAK', 'CDG', 'CDRK001287' UNION ALL
    SELECT 'CDG', 'RAK', 'RKCD001288' UNION ALL
    SELECT 'RAK', 'LHR', 'LHRK001289' UNION ALL
    SELECT 'LHR', 'RAK', 'RKLH001290' UNION ALL
    SELECT 'KRK', 'WAW', 'WAKK001291' UNION ALL
    SELECT 'WAW', 'KRK', 'KKWA001292' UNION ALL
    SELECT 'GDN', 'WAW', 'WAGD001293' UNION ALL
    SELECT 'WAW', 'GDN', 'GDWA001294' UNION ALL
    SELECT 'AGA', 'WAW', 'WAAG001295' UNION ALL
    SELECT 'WAW', 'AGA', 'AGWA001296'
) AS v
JOIN airports o ON o.airport_code = v.orig
JOIN airports d ON d.airport_code = v.dest
WHERE o.id != d.id;

-- ============================================================================
-- 4. FLIGHTS (Multiple scheduled flights across airways)
-- ============================================================================
WITH f(aw_id, airway_code, departure_time, arrival_time, total_seats, available_seats) AS (
    -- WAW -> TTU (TEWA001235)
    SELECT 'TEWA001235', 'RF-101', '2026-12-15 06:30:00', '2026-12-15 11:15:00', 180, 42 UNION ALL
    SELECT 'TEWA001235', 'RF-103', '2026-12-18 07:00:00', '2026-12-18 11:45:00', 180, 19 UNION ALL
    SELECT 'TEWA001235', 'RF-105', '2026-12-22 06:15:00', '2026-12-22 11:00:00', 189, 64 UNION ALL
    SELECT 'TEWA001235', 'RF-107', '2026-12-27 08:00:00', '2026-12-27 12:45:00', 180, 5 UNION ALL
    SELECT 'TEWA001235', 'RF-109', '2027-01-03 06:45:00', '2027-01-03 11:30:00', 180, 110 UNION ALL
    SELECT 'TEWA001235', 'RF-111', '2027-01-10 07:10:00', '2027-01-10 11:55:00', 189, 152 UNION ALL

    -- TTU -> WAW (WATE001236)
    SELECT 'WATE001236', 'RF-102', '2026-12-15 12:30:00', '2026-12-15 17:10:00', 180, 31 UNION ALL
    SELECT 'WATE001236', 'RF-104', '2026-12-18 13:00:00', '2026-12-18 17:40:00', 180, 12 UNION ALL
    SELECT 'WATE001236', 'RF-106', '2026-12-22 12:15:00', '2026-12-22 16:55:00', 189, 58 UNION ALL
    SELECT 'WATE001236', 'RF-108', '2026-12-27 14:00:00', '2026-12-27 18:40:00', 180, 0 UNION ALL
    SELECT 'WATE001236', 'RF-110', '2027-01-03 12:45:00', '2027-01-03 17:25:00', 180, 95 UNION ALL
    SELECT 'WATE001236', 'RF-112', '2027-01-10 13:15:00', '2027-12-10 17:55:00', 189, 144 UNION ALL

    -- WAW -> NDR (NDWA001237)
    SELECT 'NDWA001237', 'RF-201', '2026-12-16 09:00:00', '2026-12-16 13:20:00', 172, 27 UNION ALL
    SELECT 'NDWA001237', 'RF-203', '2026-12-20 09:30:00', '2026-12-20 13:50:00', 172, 8 UNION ALL
    SELECT 'NDWA001237', 'RF-205', '2026-12-24 08:45:00', '2026-12-24 13:05:00', 180, 49 UNION ALL
    SELECT 'NDWA001237', 'RF-207', '2026-12-29 10:00:00', '2026-12-29 14:20:00', 172, 73 UNION ALL
    SELECT 'NDWA001237', 'RF-209', '2027-01-05 09:15:00', '2027-01-05 13:35:00', 172, 128 UNION ALL

    -- NDR -> WAW (WAND001238)
    SELECT 'WAND001238', 'RF-202', '2026-12-16 14:30:00', '2026-12-16 18:45:00', 172, 34 UNION ALL
    SELECT 'WAND001238', 'RF-204', '2026-12-20 15:00:00', '2026-12-20 19:15:00', 172, 14 UNION ALL
    SELECT 'WAND001238', 'RF-206', '2026-12-24 14:15:00', '2026-12-24 18:30:00', 180, 61 UNION ALL
    SELECT 'WAND001238', 'RF-208', '2026-12-29 15:30:00', '2026-12-29 19:45:00', 172, 82 UNION ALL
    SELECT 'WAND001238', 'RF-210', '2027-01-05 14:45:00', '2027-01-05 19:00:00', 172, 130 UNION ALL

    -- WAW -> TNG (TNWA001239) & TNG -> WAW (WATN001240)
    SELECT 'TNWA001239', 'RF-301', '2026-12-17 07:20:00', '2026-12-17 11:40:00', 189, 53 UNION ALL
    SELECT 'TNWA001239', 'RF-303', '2026-12-21 07:40:00', '2026-12-21 12:00:00', 189, 22 UNION ALL
    SELECT 'TNWA001239', 'RF-305', '2026-12-26 08:10:00', '2026-12-26 12:30:00', 189, 77 UNION ALL
    SELECT 'TNWA001239', 'RF-307', '2027-01-02 07:30:00', '2027-01-02 11:50:00', 189, 119 UNION ALL
    SELECT 'WATN001240', 'RF-302', '2026-12-17 12:50:00', '2026-12-17 17:05:00', 189, 46 UNION ALL
    SELECT 'WATN001240', 'RF-304', '2026-12-21 13:10:00', '2026-12-21 17:25:00', 189, 17 UNION ALL
    SELECT 'WATN001240', 'RF-306', '2026-12-26 13:40:00', '2026-12-26 17:55:00', 189, 69 UNION ALL
    SELECT 'WATN001240', 'RF-308', '2027-01-02 13:00:00', '2027-01-02 17:15:00', 189, 108 UNION ALL

    -- WAW -> CMN (CMWA001241) & CMN -> WAW (WACM001242)
    SELECT 'CMWA001241', 'RF-401', '2026-12-14 08:00:00', '2026-12-14 12:50:00', 220, 64 UNION ALL
    SELECT 'CMWA001241', 'RF-403', '2026-12-19 08:15:00', '2026-12-19 13:05:00', 220, 38 UNION ALL
    SELECT 'CMWA001241', 'RF-405', '2026-12-23 09:00:00', '2026-12-23 13:50:00', 220, 11 UNION ALL
    SELECT 'CMWA001241', 'RF-407', '2026-12-28 08:30:00', '2026-12-28 13:20:00', 220, 89 UNION ALL
    SELECT 'CMWA001241', 'RF-409', '2027-01-04 08:00:00', '2027-01-04 12:50:00', 220, 155 UNION ALL
    SELECT 'WACM001242', 'RF-402', '2026-12-14 14:15:00', '2026-12-14 19:00:00', 220, 52 UNION ALL
    SELECT 'WACM001242', 'RF-404', '2026-12-19 14:30:00', '2026-12-19 19:15:00', 220, 29 UNION ALL
    SELECT 'WACM001242', 'RF-406', '2026-12-23 15:10:00', '2026-12-23 19:55:00', 220, 6 UNION ALL
    SELECT 'WACM001242', 'RF-408', '2026-12-28 14:45:00', '2026-12-28 19:30:00', 220, 74 UNION ALL
    SELECT 'WACM001242', 'RF-410', '2027-01-04 14:15:00', '2027-01-04 19:00:00', 220, 161 UNION ALL

    -- WAW -> RAK (RKWA001243) & RAK -> WAW (WARK001244)
    SELECT 'RKWA001243', 'RF-501', '2026-12-15 10:00:00', '2026-12-15 15:10:00', 189, 41 UNION ALL
    SELECT 'RKWA001243', 'RF-503', '2026-12-20 10:20:00', '2026-12-20 15:30:00', 189, 15 UNION ALL
    SELECT 'RKWA001243', 'RF-505', '2026-12-25 11:00:00', '2026-12-25 16:10:00', 189, 63 UNION ALL
    SELECT 'WARK001244', 'RF-502', '2026-12-15 16:30:00', '2026-12-15 21:35:00', 189, 37 UNION ALL
    SELECT 'WARK001244', 'RF-504', '2026-12-20 16:50:00', '2026-12-20 21:55:00', 189, 18 UNION ALL
    SELECT 'WARK001244', 'RF-506', '2026-12-25 17:30:00', '2026-12-25 22:35:00', 189, 55 UNION ALL

    -- European & Hub Connections
    SELECT 'LHWA001245', 'RF-601', '2026-12-14 07:15:00', '2026-12-14 08:55:00', 180, 44 UNION ALL
    SELECT 'WALH001246', 'RF-602', '2026-12-14 10:15:00', '2026-12-14 13:45:00', 180, 39 UNION ALL
    SELECT 'CDWA001247', 'RF-611', '2026-12-15 08:40:00', '2026-12-15 11:05:00', 172, 51 UNION ALL
    SELECT 'WACD001248', 'RF-612', '2026-12-15 12:20:00', '2026-12-15 14:40:00', 172, 28 UNION ALL
    SELECT 'MDWA001249', 'RF-621', '2026-12-16 06:50:00', '2026-12-16 10:35:00', 189, 60 UNION ALL
    SELECT 'WAMD001250', 'RF-622', '2026-12-16 11:50:00', '2026-12-16 15:30:00', 189, 47 UNION ALL
    SELECT 'BCWA001251', 'RF-631', '2026-12-17 09:10:00', '2026-12-17 12:25:00', 189, 33 UNION ALL
    SELECT 'WABC001252', 'RF-632', '2026-12-17 13:40:00', '2026-12-17 16:50:00', 189, 24 UNION ALL
    SELECT 'FCWA001253', 'RF-641', '2026-12-18 08:05:00', '2026-12-18 10:30:00', 172, 19 UNION ALL
    SELECT 'WAFC001254', 'RF-642', '2026-12-18 11:45:00', '2026-12-18 14:05:00', 172, 16 UNION ALL
    SELECT 'AMWA001255', 'RF-651', '2026-12-19 07:55:00', '2026-12-19 10:00:00', 180, 42 UNION ALL
    SELECT 'WAAM001256', 'RF-652', '2026-12-19 11:15:00', '2026-12-19 13:15:00', 180, 35 UNION ALL
    SELECT 'FRWA001257', 'RF-661', '2026-12-20 06:40:00', '2026-12-20 08:25:00', 172, 29 UNION ALL
    SELECT 'WAFR001258', 'RF-662', '2026-12-20 09:40:00', '2026-12-20 11:20:00', 172, 21 UNION ALL
    SELECT 'ISWA001259', 'RF-671', '2026-12-21 10:30:00', '2026-12-21 13:15:00', 220, 68 UNION ALL
    SELECT 'WAIS001260', 'RF-672', '2026-12-21 14:30:00', '2026-12-21 17:10:00', 220, 54 UNION ALL
    SELECT 'DXWA001261', 'RF-681', '2026-12-22 13:00:00', '2026-12-22 21:45:00', 310, 92 UNION ALL
    SELECT 'WADX001262', 'RF-682', '2026-12-23 01:30:00', '2026-12-23 06:30:00', 310, 78 UNION ALL

    -- Cross-connections between Morocco & Europe
    SELECT 'LHCM001263', 'RF-701', '2026-12-15 08:20:00', '2026-12-15 11:30:00', 189, 41 UNION ALL
    SELECT 'CMLH001264', 'RF-702', '2026-12-15 12:45:00', '2026-12-15 16:00:00', 189, 36 UNION ALL
    SELECT 'CDCM001265', 'RF-711', '2026-12-16 09:05:00', '2026-12-16 12:15:00', 189, 52 UNION ALL
    SELECT 'CMCD001266', 'RF-712', '2026-12-16 13:30:00', '2026-12-16 16:35:00', 189, 48 UNION ALL
    SELECT 'MDCM001267', 'RF-721', '2026-12-17 07:50:00', '2026-12-17 09:05:00', 172, 25 UNION ALL
    SELECT 'CMMD001268', 'RF-722', '2026-12-17 10:20:00', '2026-12-17 11:35:00', 172, 30 UNION ALL
    SELECT 'BCCM001269', 'RF-731', '2026-12-18 08:45:00', '2026-12-18 10:40:00', 172, 19 UNION ALL
    SELECT 'CMBC001270', 'RF-732', '2026-12-18 11:55:00', '2026-12-18 13:50:00', 172, 23 UNION ALL
    SELECT 'MDTN001277', 'RF-741', '2026-12-19 06:30:00', '2026-12-19 07:45:00', 150, 14 UNION ALL
    SELECT 'TNMD001278', 'RF-742', '2026-12-19 08:45:00', '2026-12-19 10:00:00', 150, 11 UNION ALL
    SELECT 'MDND001281', 'RF-751', '2026-12-20 07:15:00', '2026-12-20 08:45:00', 150, 18 UNION ALL
    SELECT 'NDMD001282', 'RF-752', '2026-12-20 09:45:00', '2026-12-20 11:15:00', 150, 21 UNION ALL
    SELECT 'MDTE001285', 'RF-761', '2026-12-21 06:10:00', '2026-12-21 07:30:00', 150, 9 UNION ALL
    SELECT 'TEMD001286', 'RF-762', '2026-12-21 08:30:00', '2026-12-21 09:50:00', 150, 12 UNION ALL
    SELECT 'WAKK001291', 'RF-801', '2026-12-14 06:00:00', '2026-12-14 07:00:00', 148, 32 UNION ALL
    SELECT 'KKWA001292', 'RF-802', '2026-12-14 08:00:00', '2026-12-14 09:00:00', 148, 28 UNION ALL
    SELECT 'WAGD001293', 'RF-811', '2026-12-15 07:00:00', '2026-12-15 08:05:00', 148, 40 UNION ALL
    SELECT 'GDWA001294', 'RF-812', '2026-12-15 09:05:00', '2026-12-15 10:10:00', 148, 37 UNION ALL
    SELECT 'WAAG001295', 'RF-821', '2026-12-22 09:20:00', '2026-12-22 14:40:00', 189, 56 UNION ALL
    SELECT 'AGWA001296', 'RF-822', '2026-12-22 15:40:00', '2026-12-22 20:55:00', 189, 49
)
INSERT INTO flights (airway_id, airway_code, departure_time, arrival_time, total_seats, available_seats)
SELECT a.id, f.airway_code, f.departure_time, f.arrival_time, f.total_seats, f.available_seats
FROM f
JOIN airways a ON a.airway_id = f.aw_id;

-- ============================================================================
-- 5. PASSENGERS / RESERVATIONS (Unique 10-char reservation codes + check-in flags)
-- ============================================================================
INSERT OR IGNORE INTO passengers (passenger_id, flight_id, reservation_code, checked_in)
SELECT u.id, fl.id, r.res_code, r.checked_in
FROM (
    SELECT 'karim.benali@example.com' AS email, 'RF-101' AS flight_code, 'RES1000001' AS res_code, 1 AS checked_in UNION ALL
    SELECT 'salma.elidrissi@example.com', 'RF-101', 'RES1000002', 1 UNION ALL
    SELECT 'anna.kowalska@example.com', 'RF-101', 'RES1000003', 0 UNION ALL
    SELECT 'piotr.nowak@example.com', 'RF-102', 'RES1000004', 1 UNION ALL
    SELECT 'youssef.tazi@example.com', 'RF-102', 'RES1000005', 0 UNION ALL
    SELECT 'nadia.mansouri@example.com', 'RF-103', 'RES1000006', 1 UNION ALL
    SELECT 'lukasz.zielinski@example.com', 'RF-103', 'RES1000007', 0 UNION ALL
    SELECT 'katarzyna.wojcik@example.com', 'RF-104', 'RES1000008', 1 UNION ALL
    SELECT 'mehdi.alami@example.com', 'RF-105', 'RES1000009', 0 UNION ALL
    SELECT 'fatima.zahra.b@example.com', 'RF-105', 'RES1000010', 1 UNION ALL
    SELECT 'marta.kaminska@example.com', 'RF-106', 'RES1000011', 0 UNION ALL
    SELECT 'tomasz.lewandowski@example.com', 'RF-107', 'RES1000012', 1 UNION ALL
    SELECT 'omar.chraibi@example.com', 'RF-108', 'RES1000013', 1 UNION ALL
    SELECT 'zineb.fassi@example.com', 'RF-109', 'RES1000014', 0 UNION ALL
    SELECT 'jakub.dabrowski@example.com', 'RF-110', 'RES1000015', 0 UNION ALL
    SELECT 'magdalena.kozlowska@example.com', 'RF-111', 'RES1000016', 0 UNION ALL
    SELECT 'amine.ouali@example.com', 'RF-112', 'RES1000017', 0 UNION ALL
    SELECT 'hajar.bennani@example.com', 'RF-201', 'RES1000018', 1 UNION ALL
    SELECT 'michal.jankowski@example.com', 'RF-201', 'RES1000019', 0 UNION ALL
    SELECT 'agnieszka.mazur@example.com', 'RF-202', 'RES1000020', 1 UNION ALL
    SELECT 'bilal.kettani@example.com', 'RF-203', 'RES1000021', 0 UNION ALL
    SELECT 'sara.laroui@example.com', 'RF-204', 'RES1000022', 1 UNION ALL
    SELECT 'pawel.krawczyk@example.com', 'RF-205', 'RES1000023', 0 UNION ALL
    SELECT 'natalia.piotrowska@example.com', 'RF-206', 'RES1000024', 0 UNION ALL
    SELECT 'anass.berrada@example.com', 'RF-207', 'RES1000025', 0 UNION ALL
    SELECT 'yasmine.tahiri@example.com', 'RF-208', 'RES1000026', 0 UNION ALL
    SELECT 'bartosz.grabowski@example.com', 'RF-209', 'RES1000027', 0 UNION ALL
    SELECT 'zofia.nowakowska@example.com', 'RF-210', 'RES1000028', 0 UNION ALL
    SELECT 'rachid.sefrioui@example.com', 'RF-301', 'RES1000029', 1 UNION ALL
    SELECT 'imane.filali@example.com', 'RF-301', 'RES1000030', 0 UNION ALL
    SELECT 'karim.benali@example.com', 'RF-302', 'RES1000031', 1 UNION ALL
    SELECT 'salma.elidrissi@example.com', 'RF-303', 'RES1000032', 0 UNION ALL
    SELECT 'anna.kowalska@example.com', 'RF-304', 'RES1000033', 0 UNION ALL
    SELECT 'piotr.nowak@example.com', 'RF-305', 'RES1000034', 0 UNION ALL
    SELECT 'youssef.tazi@example.com', 'RF-306', 'RES1000035', 0 UNION ALL
    SELECT 'nadia.mansouri@example.com', 'RF-401', 'RES1000036', 1 UNION ALL
    SELECT 'lukasz.zielinski@example.com', 'RF-401', 'RES1000037', 1 UNION ALL
    SELECT 'katarzyna.wojcik@example.com', 'RF-402', 'RES1000038', 0 UNION ALL
    SELECT 'mehdi.alami@example.com', 'RF-403', 'RES1000039', 1 UNION ALL
    SELECT 'fatima.zahra.b@example.com', 'RF-404', 'RES1000040', 0 UNION ALL
    SELECT 'marta.kaminska@example.com', 'RF-405', 'RES1000041', 1 UNION ALL
    SELECT 'tomasz.lewandowski@example.com', 'RF-406', 'RES1000042', 0 UNION ALL
    SELECT 'omar.chraibi@example.com', 'RF-407', 'RES1000043', 0 UNION ALL
    SELECT 'zineb.fassi@example.com', 'RF-408', 'RES1000044', 0 UNION ALL
    SELECT 'jakub.dabrowski@example.com', 'RF-501', 'RES1000045', 1 UNION ALL
    SELECT 'magdalena.kozlowska@example.com', 'RF-502', 'RES1000046', 0 UNION ALL
    SELECT 'amine.ouali@example.com', 'RF-503', 'RES1000047', 1 UNION ALL
    SELECT 'hajar.bennani@example.com', 'RF-504', 'RES1000048', 0 UNION ALL
    SELECT 'michal.jankowski@example.com', 'RF-505', 'RES1000049', 0 UNION ALL
    SELECT 'agnieszka.mazur@example.com', 'RF-506', 'RES1000050', 0 UNION ALL
    SELECT 'bilal.kettani@example.com', 'RF-601', 'RES1000051', 1 UNION ALL
    SELECT 'sara.laroui@example.com', 'RF-602', 'RES1000052', 0 UNION ALL
    SELECT 'pawel.krawczyk@example.com', 'RF-611', 'RES1000053', 1 UNION ALL
    SELECT 'natalia.piotrowska@example.com', 'RF-612', 'RES1000054', 0 UNION ALL
    SELECT 'anass.berrada@example.com', 'RF-621', 'RES1000055', 1 UNION ALL
    SELECT 'yasmine.tahiri@example.com', 'RF-622', 'RES1000056', 0 UNION ALL
    SELECT 'bartosz.grabowski@example.com', 'RF-631', 'RES1000057', 1 UNION ALL
    SELECT 'zofia.nowakowska@example.com', 'RF-632', 'RES1000058', 0 UNION ALL
    SELECT 'rachid.sefrioui@example.com', 'RF-641', 'RES1000059', 1 UNION ALL
    SELECT 'imane.filali@example.com', 'RF-642', 'RES1000060', 0 UNION ALL
    SELECT 'karim.benali@example.com', 'RF-651', 'RES1000061', 1 UNION ALL
    SELECT 'salma.elidrissi@example.com', 'RF-652', 'RES1000062', 0 UNION ALL
    SELECT 'anna.kowalska@example.com', 'RF-661', 'RES1000063', 1 UNION ALL
    SELECT 'piotr.nowak@example.com', 'RF-662', 'RES1000064', 0 UNION ALL
    SELECT 'youssef.tazi@example.com', 'RF-671', 'RES1000065', 1 UNION ALL
    SELECT 'nadia.mansouri@example.com', 'RF-672', 'RES1000066', 0 UNION ALL
    SELECT 'lukasz.zielinski@example.com', 'RF-681', 'RES1000067', 1 UNION ALL
    SELECT 'katarzyna.wojcik@example.com', 'RF-682', 'RES1000068', 0 UNION ALL
    SELECT 'mehdi.alami@example.com', 'RF-701', 'RES1000069', 1 UNION ALL
    SELECT 'fatima.zahra.b@example.com', 'RF-702', 'RES1000070', 0 UNION ALL
    SELECT 'marta.kaminska@example.com', 'RF-711', 'RES1000071', 1 UNION ALL
    SELECT 'tomasz.lewandowski@example.com', 'RF-712', 'RES1000072', 0 UNION ALL
    SELECT 'omar.chraibi@example.com', 'RF-721', 'RES1000073', 1 UNION ALL
    SELECT 'zineb.fassi@example.com', 'RF-722', 'RES1000074', 0 UNION ALL
    SELECT 'jakub.dabrowski@example.com', 'RF-731', 'RES1000075', 1 UNION ALL
    SELECT 'magdalena.kozlowska@example.com', 'RF-732', 'RES1000076', 0 UNION ALL
    SELECT 'amine.ouali@example.com', 'RF-741', 'RES1000077', 1 UNION ALL
    SELECT 'hajar.bennani@example.com', 'RF-742', 'RES1000078', 0 UNION ALL
    SELECT 'michal.jankowski@example.com', 'RF-751', 'RES1000079', 1 UNION ALL
    SELECT 'agnieszka.mazur@example.com', 'RF-752', 'RES1000080', 0 UNION ALL
    SELECT 'bilal.kettani@example.com', 'RF-761', 'RES1000081', 1 UNION ALL
    SELECT 'sara.laroui@example.com', 'RF-762', 'RES1000082', 0 UNION ALL
    SELECT 'pawel.krawczyk@example.com', 'RF-801', 'RES1000083', 1 UNION ALL
    SELECT 'natalia.piotrowska@example.com', 'RF-802', 'RES1000084', 0 UNION ALL
    SELECT 'anass.berrada@example.com', 'RF-811', 'RES1000085', 1 UNION ALL
    SELECT 'yasmine.tahiri@example.com', 'RF-812', 'RES1000086', 0 UNION ALL
    SELECT 'bartosz.grabowski@example.com', 'RF-821', 'RES1000087', 1 UNION ALL
    SELECT 'zofia.nowakowska@example.com', 'RF-822', 'RES1000088', 0 UNION ALL
    SELECT 'demo@rifair.com', 'RF-101', 'RES1000089', 1 UNION ALL
    SELECT 'demo@rifair.com', 'RF-401', 'RES1000090', 0
) AS r
JOIN users u ON LOWER(u.email) = LOWER(r.email)
JOIN flights fl ON fl.airway_code = r.flight_code;

COMMIT;