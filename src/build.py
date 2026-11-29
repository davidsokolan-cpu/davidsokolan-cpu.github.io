#!/usr/bin/env python3
"""Builds index.html for the portfolio site. Usage: build.py <output-dir>"""
import sys, html
from pathlib import Path

OUT = Path(sys.argv[1])
SRC = Path(__file__).parent
esc = html.escape

# ================================================================ the twelve parts
# Each part of AI is an organ of the agent bot. For each: the camera goes in on the figure, the organ comes out of it, and its pieces are named round it.
#   term   - what a strategist calls this part (it stands in front of the name, in the title)
#   organ  - the organ, and what its picture shows (the alt text)
#   at     - where that organ sits in the figure, in percent of the room picture: where the camera goes in, and where the organ comes out from
#   calls  - the pieces of it: (the term, what it means in plain words, where on the organ's picture it points: percent of the cut-out before its shadow margin)
#   where / career - where on my own path I learned it
#   now / can - what the agent bot can do once this part is activated
PARTS = [
    dict(id="training", name="Training", term="Foundation model", can="speaks", at=(53.3, 43.5),
         organ=("The heart", "A robotic heart: four white enamel chambers with steel valves, three glass domes of pale pink fluid, and thin cables looped round it."),
         lede="The heart. Before I ever touch it, it has read more than any person could.",
         calls=[("Pretraining", "It read most of what people have written, once.", (25, 28)),
                ("Parameters", "Billions of tuned numbers. What it learned lives here.", (48, 62)),
                ("Gradient descent", "Wrong guess, small correction, billions of times over.", (75, 72)),
                ("Fine-tuning", "A second, smaller training for one kind of work.", (75, 28)),
                ("Human feedback", "People rate its answers so it learns what good looks like.", (22, 68))],
         now="read, write and reason in plain language.",
         where="Conceptualization, 2025 to now", career="In 2025 I stepped away from selling to study: eleven certifications across AWS, Google and Salesforce, with the AWS Solutions Architect next, and testing agents every day. I call this stage conceptualization. I’m still in it, and I’m building agents now."),
    dict(id="tokens", name="Tokens and embeddings", term="Vector space", can="reads", at=(53.1, 29.0),
         organ=("The eye", "A robotic eye: a white enamel ball with a steel-ringed glass lens, a blue-lit sensor behind it, and a bundle of white cables trailing from the back."),
         lede="The eye. It reads text as pieces, and each piece becomes numbers it can work with.",
         calls=[("Token", "A piece of a word. Its unit of reading.", (27, 52)),
                ("Tokenizer", "The lens that cuts text into those pieces.", (13, 50)),
                ("Embedding", "Each token as a list of numbers, placed by meaning.", (60, 45)),
                ("Vector space", "The map where similar meanings sit close together.", (80, 62)),
                ("Token cost", "What I pay for, and how much it can hold at once.", (47, 68))],
         now="take in anything typed at it, and tell which words mean nearly the same.",
         where="Conceptualization, 2025 to now", career="Studying for my AWS AI certification is where I learned it reads numbers, not words, and that every token is a cost."),
    dict(id="attention", name="Attention", term="Model architecture", can="follows", at=(52.0, 26.3),
         organ=("The brain", "A robotic brain: two hemispheres of folded white enamel, blue-lit circuits in the folds, and a steel stem underneath."),
         lede="The brain. Every word looks at every other word and decides what matters.",
         calls=[("Self-attention", "Every word weighs every other word.", (50, 38)),
                ("Transformer", "The design built on attention. Every modern model uses it.", (28, 30)),
                ("Layers", "The same step stacked many times, each finding deeper patterns.", (72, 30)),
                ("Attention heads", "Many readers at once, each watching for something different.", (30, 63)),
                ("Context window", "How much it can keep in view at one time.", (50, 86))],
         now="follow who and what a sentence is about, across whole pages.",
         where="Conceptualization, 2025 to now", career="I learned the design under every modern model while studying for my AWS and Google AI certifications."),
    dict(id="generation", name="Generation", term="Inference", can="answers", at=(52.2, 37.0),
         organ=("The voice box", "A robotic voice box: a stack of white enamel rings under a steel mesh speaker, two steel reeds in an open housing, and a glass cylinder of pale pink fluid."),
         lede="The voice. It answers one piece at a time, each a guess at what comes next.",
         calls=[("Next-token prediction", "It writes one piece at a time, each a guess at the next.", (42, 27)),
                ("Probabilities", "Every possible next piece gets a score.", (72, 38)),
                ("Temperature", "How much chance I let into the choice.", (52, 72)),
                ("Top-k and top-p", "Only the likeliest pieces stay in the running.", (22, 60)),
                ("Cost per answer", "Every piece it writes is metered.", (22, 34))],
         now="write an answer, one piece at a time.",
         where="Salesforce, 2025", career="At Salesforce in 2025 I watched teams do manual work in ChatGPT and get a different answer each time. This part is why."),
    dict(id="prompt", name="Prompt engineering", term="Instruction layer", can="takes direction", at=(54.3, 30.5),
         organ=("The ear", "A robotic inner ear: a white enamel spiral under glass, a steel drum membrane in a ring, three small hinged levers between them, and a steel funnel."),
         lede="The ear. The words that tell it who it is, what the job is, and what good looks like.",
         calls=[("System prompt", "The standing instructions it hears before anyone speaks.", (15, 68)),
                ("Role and goal", "Who it is, and what the job is.", (30, 28)),
                ("Examples", "Show it two good answers and it follows the pattern.", (47, 44)),
                ("Output format", "The exact shape I want the answer in.", (70, 60)),
                ("Limits", "What it must never say or invent.", (84, 32))],
         now="act like it works here: the right role, tone and format.",
         where="Springuru, 2025 to now", career="My Springuru agent only worked once I told it who it was and what never to invent."),
    dict(id="context", name="Context engineering", term="Context management", can="knows today", at=(52.0, 40.5),
         organ=("The memory core", "A robotic memory core: a glass cartridge holding a stack of thin lit wafers, clamped in a white enamel cradle with pins underneath and loops of fine cable."),
         lede="Its working memory. Everything in front of it when it answers: instructions, history, documents, tool results.",
         calls=[("Short-term memory", "This conversation, kept in view.", (45, 20)),
                ("Long-term memory", "What it carries from one session to the next.", (52, 45)),
                ("Token budget", "Finite space. Everything in view has to earn its place.", (60, 68)),
                ("Caching", "Reuse what it already read instead of paying twice.", (18, 70)),
                ("What to leave out", "Less in view, sharper answers.", (70, 86))],
         now="answer about today: this account, this order, this policy.",
         where="Salesforce Marketing Cloud, 2022–23", career="Selling Marketing Cloud to banks taught me the right offer depends on what the customer just did."),
    dict(id="rag", name="RAG", term="Knowledge grounding", can="looks it up", at=(51.2, 44.5),
         organ=("The lungs", "A pair of robotic lungs: two lobes of white ribbed bellows with branching glass airways inside, joined at a steel windpipe."),
         lede="The lungs. It breathes in the facts first, then answers from what it found.",
         calls=[("Chunking", "Documents cut into pieces small enough to find.", (18, 40)),
                ("Search", "Find the pieces closest in meaning to the question.", (50, 12)),
                ("Reranking", "Put the best few on top.", (50, 33)),
                ("Grounding", "Answer from what was found, not from memory.", (67, 58)),
                ("Sources", "Show where each answer came from.", (82, 82))],
         now="look it up first and show where the answer came from.",
         where="Springuru, 2025 to now", career="I gave my agent a knowledge library so it answers from Springuru’s facts, not guesses."),
    dict(id="tools", name="Tools and MCP", term="Integration layer", can="does the work", at=(61.5, 56.0),
         organ=("The hand", "A robotic hand, detached at the wrist: white enamel finger segments, steel tendons and knuckles, and a steel connector ring with pins."),
         lede="The hands. A tool is one thing it can do in another system. MCP is the standard plug that connects them.",
         calls=[("Tool call", "It asks a system to do one thing, and waits for the result.", (15, 72)),
                ("MCP server", "The standard plug. Connect a system once, use it anywhere.", (88, 25)),
                ("API", "The door each system opens for it.", (72, 45)),
                ("Structured output", "Answers in a shape software can read.", (45, 72)),
                ("Permissions", "Which tools it may touch, and which it may not.", (48, 33))],
         now="reach into other systems and do the work there.",
         where="Amazon Pay, 2020–22", career="Amazon Pay was an API plug-in. Every store platform needed different pieces switched on before a payment could flow."),
    dict(id="harness", name="Agent harness", term="Orchestration", can="runs a job", at=(52.1, 41.5),
         organ=("The spine", "A robotic spine: a column of white enamel vertebrae with steel discs, a cable trunk down the back, and a steel shoulder bar with two ball joints at the top."),
         lede="The spine. Everything that holds the model up so it can do real work: the loop, the tools, the memory, the limits.",
         calls=[("Context", "What it sees at every step.", (10, 18)),
                ("Saved state", "Where it was, so a long job can pick up again.", (47, 45)),
                ("Tools and workspace", "What it can use, and where it works.", (90, 18)),
                ("Run controls", "Step limits, budgets and stop conditions.", (66, 55)),
                ("Evaluate and improve", "Check the result, feed it back, run again.", (47, 90))],
         now="run a job step by step, inside limits I set.",
         where="Verizon VoIP, 2014–20", career="At Verizon I sold VoIP: cloud calling with auto-receptionists that answered and routed every call on their own."),
    dict(id="agents", name="Agents", term="Agentic workflows", can="finishes it", at=(54.5, 70.0),
         organ=("The leg", "A robotic leg from the knee down: a steel socket and knee joint with two small pistons, a white enamel shin, and a jointed foot."),
         lede="The legs. It plans, acts, checks the result, and goes again until the job is done.",
         calls=[("Planning", "It breaks a goal into steps before it moves.", (50, 8)),
                ("Agent loop", "Plan, act, check, repeat.", (45, 38)),
                ("Parallel", "Several steps at once when none waits on another.", (74, 25)),
                ("Pipeline", "One step hands its result to the next.", (48, 62)),
                ("Manager and workers", "One agent directs, others carry out.", (52, 82)),
                ("Human handoff", "It knows when to stop and ask a person.", (38, 95))],
         now="take a goal and carry it to the finish on its own.",
         where="Toast, 2024–25", career="At Toast the deals closed on one idea: give owners and staff their time back while the system does the manual work. Toast also brought me into its AI initiative on automating the sales process."),
    dict(id="data", name="Data", term="Data foundation", can="knows the customer", at=(52.1, 50.5),
         organ=("The stomach", "A robotic stomach: a curved white enamel vessel with a glass window onto pale pink fluid, a steel intake at the top, an outlet below, and filter rings down one side."),
         lede="The stomach. It runs on whatever it’s fed, so I feed it clean, connected records.",
         calls=[("Clean data", "It can only be as right as what it’s fed.", (18, 10)),
                ("Identity resolution", "Working out that three records are one person.", (18, 45)),
                ("Unified profile", "One record for one customer, across every system.", (58, 45)),
                ("Zero copy", "Read the data where it lives instead of moving it.", (88, 60)),
                ("Storage", "Where it all sits: warehouses, lakes, databases.", (27, 90))],
         now="recognise one customer across every system.",
         where="Toast, 2024–25, and Springuru", career="Toast connected a restaurant straight to its vendors, warned owners before stock ran out, and showed them when ingredient prices moved. At Springuru I merged 53 profiles into 28 real customers."),
    dict(id="trust", name="Trust and control", term="AI governance", can="can be trusted", at=(45.8, 49.0),
         organ=("The skin", "A section of robotic skin with its layers fanned apart: a white enamel shell, a fine steel mesh, a sensor film dotted with blue lights, and a clear gel layer, joined at a steel hinge."),
         lede="The skin. The layer between it and the world: rules it cannot cross, proof it behaves, and my hand on the switch.",
         calls=[("Human in the loop", "A person approves the moves that matter.", (30, 10)),
                ("Permissions", "What it may see and do, set per person.", (22, 45)),
                ("Prompt injection", "Text that tries to hijack it. This layer keeps it out.", (40, 78)),
                ("Evals", "Tests it has to pass before it meets a customer.", (62, 48)),
                ("Tracing", "A record of every step it took, and why.", (82, 75))],
         now="be trusted with real customers.",
         where="Verizon, 2014–20, and Amazon Pay, 2020–22", career="At Verizon, alongside VoIP, I sold device management: the controls that lock or wipe a company device from anywhere. At Amazon Pay the objection was Amazon seeing every transaction. My answer: the data is there to help you sell more, not to compete with you."),
]
# the hose routes in the room picture, machine to figure (traced by hand)
HOSES = {
    'training': 'M224,929C242,931 300,938 331,943C362,947 387,953 408,957C429,962 440,967 458,969C476,971 500,964 516,969C533,973 544,982 557,996C569,1009 581,1031 590,1051C599,1071 604,1090 611,1114C618,1138 625,1168 631,1195C638,1221 643,1247 651,1273C659,1299 669,1327 680,1351C691,1374 702,1398 717,1416C732,1434 749,1449 771,1461C792,1473 817,1481 846,1489C874,1496 910,1503 942,1506C974,1509 1010,1509 1039,1508C1068,1507 1093,1504 1115,1499C1136,1493 1153,1487 1167,1477C1182,1467 1191,1454 1202,1438C1212,1422 1222,1403 1229,1382C1237,1362 1243,1339 1249,1315C1254,1291 1259,1262 1263,1236C1267,1211 1270,1184 1273,1161C1277,1139 1279,1119 1286,1103C1293,1087 1308,1076 1318,1065C1329,1053 1342,1046 1350,1035C1358,1024 1367,1020 1368,998C1369,976 1362,935 1358,902C1354,869 1346,832 1346,800C1346,769 1349,738 1357,714C1365,689 1377,665 1393,652C1409,638 1435,635 1453,631C1472,627 1488,634 1504,628C1521,622 1539,609 1553,594C1567,579 1578,559 1588,538C1598,518 1608,481 1612,470',
    'attention': 'M363,1000C372,998 404,994 419,991C435,987 439,980 455,979C470,977 497,977 513,981C529,984 538,989 550,1002C561,1014 573,1035 582,1055C591,1074 596,1093 602,1116C609,1140 616,1170 623,1197C629,1223 634,1250 642,1276C651,1302 661,1330 672,1355C683,1379 694,1403 710,1422C726,1441 744,1456 766,1469C789,1481 814,1490 843,1497C872,1505 909,1512 941,1515C974,1518 1010,1518 1039,1517C1069,1516 1095,1513 1117,1507C1139,1502 1157,1495 1173,1484C1188,1474 1198,1459 1209,1443C1220,1426 1230,1406 1238,1385C1246,1364 1252,1342 1257,1317C1263,1292 1268,1264 1272,1238C1276,1212 1279,1185 1282,1163C1286,1141 1287,1122 1294,1107C1301,1091 1314,1082 1325,1071C1336,1060 1350,1054 1359,1042C1369,1030 1377,1017 1382,998C1387,979 1384,954 1390,929C1396,904 1407,874 1418,849C1428,824 1448,791 1454,779',
    'prompt': 'M526,832C530,844 550,883 553,905C556,926 547,947 542,961C537,975 525,980 525,988C525,996 535,996 543,1008C551,1020 565,1040 574,1058C582,1077 587,1095 594,1119C601,1142 607,1172 614,1199C621,1226 626,1252 634,1279C642,1305 652,1334 664,1358C675,1383 687,1408 703,1427C719,1447 739,1463 762,1477C785,1490 811,1498 841,1506C871,1514 907,1521 940,1524C974,1527 1010,1527 1040,1526C1070,1525 1096,1522 1119,1516C1142,1510 1161,1503 1178,1492C1194,1480 1205,1465 1217,1448C1228,1431 1238,1410 1246,1389C1255,1367 1260,1344 1266,1319C1272,1294 1277,1265 1281,1239C1285,1214 1288,1186 1291,1164C1295,1143 1296,1125 1302,1110C1309,1096 1321,1088 1331,1077C1342,1066 1355,1059 1365,1046C1374,1033 1375,1016 1387,998C1400,980 1420,961 1438,939C1457,916 1479,886 1499,861C1519,836 1541,810 1559,791C1578,773 1603,756 1612,749',
    'generation': 'M465,1283C479,1285 523,1294 550,1297C577,1301 609,1293 627,1304C645,1315 645,1340 657,1362C668,1383 679,1413 696,1433C713,1454 734,1471 758,1484C781,1498 808,1507 839,1515C869,1523 906,1530 940,1533C973,1536 1010,1536 1040,1535C1071,1534 1097,1531 1121,1525C1145,1519 1166,1511 1183,1499C1200,1487 1212,1471 1224,1453C1236,1435 1246,1414 1255,1392C1263,1370 1269,1346 1275,1321C1281,1296 1286,1267 1290,1241C1294,1215 1296,1187 1300,1166C1303,1145 1304,1128 1311,1114C1317,1100 1327,1094 1338,1083C1348,1073 1362,1064 1371,1050C1380,1037 1379,1017 1392,1002C1406,987 1428,980 1451,962C1474,943 1504,914 1531,893C1557,871 1598,843 1612,833',
    'harness': 'M982,581C973,583 944,583 928,593C913,603 897,604 889,639C881,673 884,746 882,800C879,853 878,913 876,960C874,1006 874,1053 870,1078C866,1103 857,1101 851,1110C845,1118 833,1120 834,1131C836,1142 851,1159 861,1173C871,1187 882,1202 895,1215C909,1228 926,1241 943,1250C960,1260 979,1266 996,1271C1013,1277 1033,1279 1045,1283C1057,1287 1066,1290 1069,1296C1072,1301 1071,1309 1064,1317C1056,1325 1037,1334 1026,1345C1014,1355 997,1368 994,1381C992,1395 1000,1413 1012,1424C1024,1434 1048,1437 1067,1442C1085,1446 1104,1448 1123,1450C1143,1452 1163,1456 1181,1454C1199,1452 1220,1449 1233,1439C1247,1430 1255,1415 1263,1395C1271,1376 1278,1349 1284,1323C1290,1298 1295,1268 1299,1242C1303,1216 1305,1188 1309,1167C1312,1147 1313,1131 1319,1118C1325,1105 1334,1100 1344,1090C1354,1079 1369,1071 1379,1056C1389,1041 1400,1028 1404,1002C1408,976 1400,934 1402,901C1404,868 1405,831 1413,804C1421,777 1436,756 1451,739C1465,722 1480,713 1498,703C1516,692 1539,682 1558,676C1577,670 1594,670 1612,669C1630,668 1647,667 1667,671C1687,675 1722,689 1733,693',
    'agents': 'M716,662C717,679 714,730 725,762C736,795 762,833 781,858C801,882 830,886 841,910C851,934 844,971 843,1000C842,1030 840,1065 837,1087C834,1109 823,1116 825,1132C828,1147 843,1164 854,1179C864,1194 875,1209 889,1222C903,1235 922,1248 939,1258C956,1268 976,1274 993,1280C1010,1285 1030,1288 1042,1291C1053,1295 1059,1296 1061,1300C1064,1303 1063,1305 1056,1312C1049,1318 1031,1327 1020,1338C1008,1349 988,1364 986,1379C984,1395 994,1419 1007,1431C1020,1443 1046,1446 1065,1450C1084,1455 1103,1457 1123,1459C1142,1461 1163,1465 1182,1463C1201,1461 1223,1457 1238,1447C1253,1436 1262,1419 1271,1399C1280,1379 1286,1351 1292,1325C1298,1299 1303,1270 1308,1244C1312,1218 1315,1189 1318,1169C1320,1149 1316,1133 1321,1122C1326,1112 1334,1110 1349,1105C1364,1100 1388,1091 1409,1091C1431,1091 1453,1096 1476,1104C1500,1113 1539,1135 1551,1141',
    'data': 'M2820,919C2800,921 2730,930 2700,929C2670,929 2657,917 2639,917C2622,917 2607,923 2596,930C2585,937 2581,936 2575,957C2568,977 2562,1020 2556,1053C2550,1086 2545,1119 2540,1153C2534,1186 2531,1222 2522,1255C2514,1287 2502,1318 2488,1348C2474,1377 2459,1409 2437,1432C2416,1455 2386,1473 2360,1486C2334,1499 2310,1505 2283,1510C2256,1514 2225,1516 2199,1514C2172,1512 2148,1508 2123,1499C2099,1489 2072,1474 2050,1456C2029,1438 2012,1416 1997,1391C1981,1366 1970,1337 1959,1306C1948,1275 1937,1235 1929,1205C1921,1174 1919,1143 1911,1125C1904,1106 1895,1106 1885,1095C1875,1083 1859,1073 1850,1058C1841,1044 1842,1021 1832,1007C1821,993 1803,984 1786,972C1769,960 1745,947 1728,935C1711,923 1692,908 1685,902',
    'trust': 'M2971,796C2972,814 2985,871 2974,903C2963,934 2941,970 2905,987C2869,1003 2802,1006 2758,1004C2714,1002 2668,983 2640,973C2612,963 2600,947 2591,945C2581,943 2587,942 2583,960C2579,978 2570,1022 2565,1055C2559,1087 2554,1121 2549,1154C2543,1188 2540,1224 2531,1257C2522,1290 2511,1321 2496,1352C2482,1382 2466,1415 2444,1438C2422,1462 2391,1481 2364,1494C2338,1508 2312,1514 2285,1519C2257,1523 2224,1525 2198,1523C2173,1521 2157,1508 2132,1509C2106,1510 2077,1521 2045,1527C2014,1533 1977,1541 1943,1546C1909,1551 1873,1555 1841,1556C1809,1557 1778,1554 1750,1551C1721,1548 1682,1540 1669,1538',
    'context': 'M2546,721C2549,734 2558,775 2564,800C2570,824 2578,849 2582,865C2586,882 2586,889 2589,898C2591,908 2602,913 2598,922C2594,931 2575,932 2566,953C2558,975 2553,1019 2547,1052C2541,1085 2536,1118 2531,1151C2525,1185 2522,1220 2514,1252C2505,1284 2494,1315 2480,1344C2466,1373 2451,1404 2431,1426C2410,1448 2381,1466 2356,1478C2331,1491 2308,1496 2282,1501C2255,1505 2225,1507 2199,1505C2174,1503 2151,1500 2127,1490C2103,1481 2077,1466 2056,1449C2036,1432 2019,1411 2004,1387C1990,1362 1979,1334 1968,1303C1956,1272 1945,1233 1937,1202C1929,1172 1927,1141 1920,1121C1912,1102 1903,1098 1893,1087C1882,1076 1867,1067 1858,1053C1848,1039 1840,1018 1836,1001C1833,984 1838,969 1838,950C1838,931 1838,899 1838,889',
    'tools': 'M2237,758C2247,769 2280,807 2299,824C2317,840 2335,846 2350,856C2364,865 2382,858 2387,882C2393,906 2383,964 2383,1000C2383,1036 2386,1069 2386,1100C2386,1131 2387,1165 2383,1189C2379,1212 2374,1224 2364,1240C2354,1257 2342,1274 2324,1288C2307,1301 2283,1313 2259,1322C2235,1330 2204,1336 2179,1339C2153,1343 2127,1343 2105,1343C2082,1343 2064,1350 2043,1342C2023,1334 1998,1319 1984,1295C1969,1271 1963,1228 1955,1198C1947,1168 1945,1135 1936,1115C1928,1094 1915,1088 1903,1077C1892,1066 1871,1061 1867,1049C1864,1036 1877,1015 1883,1002C1890,988 1897,976 1906,966C1915,957 1931,949 1936,946',
    'tokens': 'M2220,1023C2228,1026 2256,1027 2268,1040C2280,1053 2289,1075 2292,1100C2295,1125 2292,1164 2286,1190C2280,1216 2270,1237 2256,1255C2242,1273 2224,1286 2200,1300C2176,1314 2137,1328 2110,1336C2083,1344 2062,1356 2040,1350C2018,1344 1992,1325 1976,1300C1960,1275 1954,1230 1946,1200C1938,1170 1936,1138 1928,1118C1920,1098 1909,1093 1898,1082C1887,1071 1872,1064 1862,1050C1852,1036 1843,1025 1840,1000C1837,975 1843,933 1846,900C1849,867 1859,830 1860,800C1861,770 1857,744 1850,722C1843,700 1833,680 1820,668C1807,656 1787,650 1770,648C1753,646 1738,655 1720,654C1702,653 1683,644 1665,640C1647,636 1621,630 1612,628',
    'rag': 'M2433,1106C2428,1113 2412,1135 2404,1148C2396,1161 2393,1170 2386,1185C2378,1200 2372,1222 2360,1238C2349,1254 2336,1268 2319,1281C2302,1293 2280,1305 2256,1313C2232,1321 2203,1327 2178,1330C2152,1334 2128,1334 2105,1334C2081,1334 2058,1329 2037,1332C2016,1336 1997,1348 1979,1355C1961,1362 1943,1372 1927,1376C1912,1380 1904,1383 1887,1381C1869,1380 1847,1374 1823,1365C1799,1356 1768,1337 1741,1327C1715,1316 1676,1308 1663,1304',
}
N = len(PARTS)
# v18: the lab is a huge white hall, tall, shot wide. The agent bot leans back in the bed in the middle; its twelve units are the machines standing on the tables round it,
# each with hoses to it. Each part of AI is an organ of it. For each part the camera goes in on the figure where that organ sits, the room goes soft, the organ comes out
# and stands in the middle of the screen, and its pieces are named round it, one by one, and stay. Then the organ goes back in, the camera pulls back, the part is activated:
# its panel turns human and green liquid runs through its hoses.
# The film opens and closes right in on the face. My own path runs through it: at the start, on every part (where I learned it), and at the end.
# body.json: where each part lands on the figure, which machine it lives in and which side that is. suit.json: the cut panels. organs.json: the size of each organ's cut-out (key.py).
# face.json: where the two close-ups of the face sit on the wide shot. tube.json: the glass tube that comes down round it and fills with pink liquid. HOSES: the hose routes in the picture.
import json
BODY, SUIT, FACE, TUBE, ORG = (json.loads((SRC / f).read_text()) for f in ("body.json", "suit.json", "face.json", "tube.json", "organs.json"))
PW, PH = 3072, 1714
ROWS = {"lt": 0, "rt": 0}
for i, p in enumerate(PARTS):
    b = BODY[p["id"]]
    p["pin"], p["pin2"], p["box"], p["home"], p["side"] = b["pin"], b.get("pin2"), SUIT[p["id"]], b["home"], b["side"]
    p["row"] = ROWS[p["side"]]; ROWS[p["side"]] += 1      # its line in the list of names on that side of the room
WORD = {11: "Eleven", 12: "Twelve", 13: "Thirteen"}[N]
LEN = dict(hero=3.2, part=3.2, fin=4.2)
# where I have been, in order. Every part lights the stop it was learned at
STOPS = [("Verizon", "2014–20"), ("Amazon", "2020–22"), ("Salesforce", "2022–23"), ("Toast", "2024–25"), ("Salesforce", "2025"), ("Springuru", "2025 to now"), ("11 certifications", "AWS, Google, Salesforce")]
Z = .95        # a part's title stays up until the part is over
OUT_Z = .8     # the organ, and everything named round it, goes back in here

def k(a, z=None, d=None, zd=None):
    s = f"--a:{a}" + (f";--z:{z}" if z is not None else "") + (f";--d:{d}" if d is not None else "") + (f";--zd:{zd}" if zd is not None else "")
    return f'style="{s}"'

# my mark: a folded-paper rose with a paper butterfly, my own drawing.
# The mark signs every organ, and stands in a few places in the room and round the page
MK = '<svg class="mk" viewBox="0 0 60 56" aria-hidden="true" focusable="false"><use href="#mark"/></svg>'

def part_html(i, p):
    o = ORG[p["id"]]; calls = p["calls"]; n = len(calls)
    # where each piece is on the cut-out as it is saved (it has a margin for its shadow)
    at = [((o["pad"] + x / 100 * o["iw"]) / o["w"] * 100, (o["pad"] + y / 100 * o["ih"]) / o["h"] * 100) for _, _, (x, y) in calls]
    # the pieces on the left half of the organ are named down the left of it, the others down the right; top to bottom on each side, so no two lines cross
    order = sorted(range(n), key=lambda j: at[j][0])
    cols = (sorted(order[:(n + 1) // 2], key=lambda j: at[j][1]), sorted(order[(n + 1) // 2:], key=lambda j: at[j][1]))
    place = {j: (c, r, len(col)) for c, col in zip("LR", cols) for r, j in enumerate(col)}
    a0 = lambda j: round(.32 + j * .05, 2)
    li = "".join(f'<li class="call {place[j][0]} k rise" data-j="{j}" style="--a:{a0(j)};--d:.04;--z:{OUT_Z};--zd:.04;--r:{place[j][1]};--n:{place[j][2]}"><i>{j + 1}</i><b>{esc(t)}</b><span>{esc(d)}</span></li>'
                 for j, (t, d, _) in enumerate(calls))
    spots = "".join(f'<i class="spot k" data-j="{j}" style="left:{x:.1f}%;top:{y:.1f}%;--a:{a0(j)};--d:.03;--z:{OUT_Z};--zd:.04">{j + 1}</i>' for j, (x, y) in enumerate(at))
    return f"""
<section class="scene part {p["side"]}" id="{p["id"]}" data-k="{i}" data-len="{LEN["part"]}" data-name="{esc(p["name"])}" data-at="{p["at"][0]},{p["at"][1]}">
  <span class="haze k" {k(.03, Z, .06, .04)} aria-hidden="true"></span>
  <header class="ptitle k" {k(.12, .84, .05, .03)}>
    <p class="eyebrow">Part {i + 1} of {N} <span>{esc(p["organ"][0])}</span></p>
    <div class="trow"><h2 class="wide"><span class="tt">{esc(p["term"])}</span> <span class="pn">{esc(p["name"])}</span></h2></div>
  </header>
  <p class="lede k rise" {k(.2, OUT_Z, .05, .04)}>{esc(p["lede"])}</p>
  <figure class="organ" style="--ar:{o["w"] / o["h"]:.4f}"><img src="assets/organ-{p["id"]}.webp" width="{o["w"]}" height="{o["h"]}" alt="{esc(p["organ"][1])}" decoding="async" loading="lazy">{spots}{MK.replace('class="mk"', 'class="mk osig"')}</figure>
  <ol class="calls" aria-label="What is in it">{li}</ol>
  <div class="career k rise" {k(.12, OUT_Z, .05, .04)}><b>Where I learned it <span>{esc(p["where"])}</span></b><p>{esc(p["career"])}</p><p class="nowcan"><b>Now it can</b> {esc(p["now"])}</p></div>
  <svg class="lines" aria-hidden="true" focusable="false"></svg>
</section>"""

def face_html(key, name, extra=""):
    f = FACE[key]; b, m, l = f["box"], f["mask"], f["lid"]
    lens = f'<i class="lens" style="left:{f["lens"][0]}%;top:{f["lens"][1]}%"></i>' if "lens" in f else ""
    return (f'<div class="face {key}" style="left:{b[0]}%;top:{b[1]}%;width:{b[2]}%;height:{b[3]}%;--ex:{m[0]}%;--ey:{m[1]}%;--erx:{m[2]}%;--ery:{m[3]}%">'
            f'<img src="assets/{name}.webp" width="{PW}" height="{PH}" alt="" decoding="async"{extra}>'
            f'<img class="lid" src="assets/{name.replace("face", "lid")}.webp" alt="" decoding="async"{extra} style="left:{l[0]}%;top:{l[1]}%;width:{l[2]}%;height:{l[3]}%">{lens}</div>')

# a readout on the glass of the two technicians who stand at the bed: rows of light ticking across the visor (where each visor is, in percent of the room picture, and its outline inside that box)
VISORS = [("a", (37.5, 22.5, 4.7, 5.1), "0 13.7%,23.4% 0,100% 74.5%,72.3% 100%,23.4% 96%"), ("b", (62.7, 22.5, 4.7, 5.2), "100% 15.4%,76.6% 0,0 76.9%,27.7% 100%,76.6% 94%")]

def table_html():
    pins = "".join(f'<span class="pin" data-k="{i}" style="left:{p["pin"][0]}%;top:{p["pin"][1]}%"></span>' for i, p in enumerate(PARTS))
    pins += "".join(f'<span class="pin twin" data-k="{i}" style="left:{p["pin2"][0]}%;top:{p["pin2"][1]}%"></span>' for i, p in enumerate(PARTS) if p["pin2"])
    # a numbered lamp on each machine, and the same number beside its name in the list; at the end each name also says what the agent bot can do now
    marks = "".join(f'<a class="mark" data-k="{i}" href="#{p["id"]}" style="left:{p["home"][0]}%;top:{p["home"][1]}%" aria-label="Part {i + 1}: {esc(p["name"])}"><b>{i + 1}</b></a>' for i, p in enumerate(PARTS))
    tags = "".join(f'<a class="tag {p["side"]}" data-k="{i}" href="#{p["id"]}" style="--row:{p["row"]};--ha:{.69 + i * .014:.3f};--a:{.42 + i * .009:.3f}"><b>{i + 1}</b><span>{esc(p["name"])}</span><em>{esc(p["can"])}</em></a>' for i, p in enumerate(PARTS))
    suits = "".join(f'<img class="suit" src="assets/suit-{p["id"]}.webp" alt="" decoding="async" style="left:{p["box"][0]}%;top:{p["box"][1]}%;width:{p["box"][2]}%;height:{p["box"][3]}%">' for p in PARTS)
    # the mark in the room: on the wall over the head of the bed, and on its footrest
    stamps = "".join(MK.replace('class="mk"', f'class="mk stamp" style="left:{x}%;top:{y}%;width:{w}%"') for x, y, w in ((52.1, 15.6, 1.5), (52.0, 96.4, 1.2)))
    visors = "".join(f'<i class="visor {c}" aria-hidden="true" style="left:{b[0]}%;top:{b[1]}%;width:{b[2]}%;height:{b[3]}%;clip-path:polygon({poly})"><b></b></i>' for c, b, poly in VISORS)
    # every machine has a line to the figure that lights green once that part is activated, with white running in and grey running back out
    tb = TUBE["box"]; tbox = f'left:{tb[0]}%;top:{tb[1]}%;width:{tb[2]}%;height:{tb[3]}%'
    # the clear hoses in the picture, from each machine across the floor to the figure: glass, the green liquid (it loads in from the machine end), and the glints moving in it
    hoses = "".join(f'<g class="wire" data-k="{i}"><path class="hcase" d="{HOSES[p["id"]]}"/><path class="hliq" pathLength="1" d="{HOSES[p["id"]]}"/><path class="hflow" d="{HOSES[p["id"]]}"/></g>' for i, p in enumerate(PARTS))
    return f'''<div class="table"><div class="tcrop"><div class="tplate">
  <img class="attic" src="assets/attic.jpg" width="{PW}" height="343" alt="" decoding="async">
  <img class="shot" src="assets/lab.jpg" width="{PW}" height="{PH}" fetchpriority="high" alt="An enormous all-white lab: rows of tall white columns run far back into the distance under a very high ceiling. In the middle the agent bot leans back in a white operating bed, facing us: a white machine body, half of the face still a machine, long black hair, and dozens of thin clear tubes plugged in. On fixed white tables around it stand a glass cylinder holding a heart in liquid, tape decks, amplifiers, a monitor, a synthesizer and a mixing desk, all white, fitted with drip chambers and fluid lines, with clear hoses running to the bed. Five technicians in white hooded suits, ear defenders and amber visors work like a surgical team: one adjusts a fluid bag, one holds a syringe, and the two at the bed lean in and work on it with their hands.">
  <video class="live" muted loop playsinline preload="none" data-src="assets/lab.mp4" aria-hidden="true"></video>
  {suits}
  <img class="final" src="assets/final.jpg" width="{PW}" height="{PH}" fetchpriority="low" alt="The agent bot leans back in the bed, finished: long black hair, one green eye and one brown, a dark bodysuit with thin green lines, and one side of the face still a white machine. The five technicians have stepped back and stand looking on, and the tall white hall runs far back behind them.">
  <svg class="hoses" viewBox="0 0 {PW} {PH}" preserveAspectRatio="none" aria-hidden="true" focusable="false">{hoses}</svg>
  <div class="tubex" style="{tbox}" aria-hidden="true"><div class="tubein"><i class="liq back"></i></div></div>
  {face_html("f0", "face")}{face_html("f2", "face-final", ' fetchpriority="low"')}
  <div class="tubeg" style="{tbox}" aria-hidden="true"><i class="liq front"></i><i class="surf"></i><i class="tglass"></i><i class="trim"></i></div>
  {stamps}
  {pins}{marks}
  <img class="soft" src="assets/soft.jpg" width="1280" height="714" alt="" decoding="async" aria-hidden="true"></div></div>
  <nav class="chart" aria-label="The {WORD.lower()} parts, by machine">{tags}</nav></div>'''

DEFS = '''<svg class="defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>
<linearGradient id="gCase" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="s-enamel"/><stop offset="1" class="s-shade"/></linearGradient>
<linearGradient id="gPane" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="s-glass-hi"/><stop offset="1" class="s-glass"/></linearGradient>
<linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="s-sky-hi"/><stop offset="1" class="s-sky"/></linearGradient>
<symbol id="mark" viewBox="0 0 60 56"><g transform="translate(26,32) scale(.5)" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"><polygon points="0,-46 43.7,-14.2 27,37.2 -27,37.2 -43.7,-14.2"/><polygon points="17.6,-24.3 28.5,9.3 0,30 -28.5,9.3 -17.6,-24.3"/><path d="M0-46L17.6-24.3M0-46L-17.6-24.3M43.7-14.2L17.6-24.3M43.7-14.2L28.5 9.3M27 37.2L28.5 9.3M27 37.2L0 30M-27 37.2L0 30M-27 37.2L-28.5 9.3M-43.7-14.2L-28.5 9.3M-43.7-14.2L-17.6-24.3M17.6-24.3L14.3-4.6M28.5 9.3L8.8 12.1M0 30L-8.8 12.1M-28.5 9.3L-14.3-4.6M-17.6-24.3L0-15"/><polygon points="0,-15 14.3,-4.6 8.8,12.1 -8.8,12.1 -14.3,-4.6" fill="currentColor"/></g><path fill="currentColor" d="M48 13 58 1 56 14ZM47 13 39 3 42 15ZM49 15 56 16 53 21ZM47 15 42 17 45 22Z"/></symbol>
<radialGradient id="gKnob" cx=".35" cy=".3" r=".9"><stop offset="0" class="s-knob-hi"/><stop offset="1" class="s-knob"/></radialGradient>
</defs></svg>'''

METER = '''<svg class="meter" viewBox="0 0 200 120" role="img" aria-label="How much of it is human">
<rect class="m-face" x="0" y="0" width="200" height="120" rx="6"/>
<path class="m-arc" d="M15.7 79.3A110 110 0 0 1 184.3 79.3"/><path class="m-arc" d="M15.7 79.3L23.4 85.7M53.5 50.3L57.7 59.4M100 40V50M146.5 50.3L142.3 59.4M184.3 79.3L176.6 85.7"/>
<line class="m-hand" x1="100" y1="150" x2="100" y2="46"/></svg>'''

total = LEN["hero"] + LEN["part"] * N + LEN["fin"]
dots = "".join(f'<a class="dot" href="#{p["id"]}" data-k="{i}" aria-label="Part {i + 1}: {esc(p["name"])}"></a>' for i, p in enumerate(PARTS))
# (my path, then the line that explains it, take turns in the same place under the headline)
track = "".join(f'<li class="k" style="--a:{.33 + j * .02:.3f};--d:.03;--z:.535;--zd:.025"><i></i><b>{esc(a)}</b><span>{esc(b)}</span></li>' for j, (a, b) in enumerate(STOPS))

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How I Build an Agent</title>
<meta name="description" content="David Sokolan builds AI agents. Twelve years in tech and telecom sales, then a builder. This is how an agent bot comes alive: {WORD.lower()} organs, {WORD.lower()} parts of AI, from training and tokens to RAG, MCP, the agent harness, and trust.">
<meta property="og:type" content="website">
<meta property="og:title" content="How I Build an Agent">
<meta property="og:description" content="David Sokolan builds AI agents. This is how one comes alive, part by part, and how I got here.">
<meta property="og:url" content="https://davidsokolan-cpu.github.io/">
<meta property="og:image" content="https://davidsokolan-cpu.github.io/assets/agent.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230d0f10'/%3E%3Ccircle cx='16' cy='16' r='6' fill='%2315a268'/%3E%3C/svg%3E">
<link rel="preload" href="assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/lab.jpg" as="image">
<link rel="preload" href="assets/face.webp" as="image">
<style>
{(SRC / "v4.css").read_text()}
{(SRC / "gear.css").read_text()}
</style>
</head>
<body>
{DEFS}
<header class="bar">
  <a class="bar-name wide" href="#top">{MK}David Sokolan</a>
  <div class="bar-right">
    <span class="bar-now" aria-live="polite"></span>
    <nav class="dots" aria-label="The {WORD.lower()} parts">{dots}</nav>
    <div class="bar-meter">{METER}</div>
  </div>
</header>

<main id="top">
<div class="film" style="--total:{total:.2f}">
<div class="screen">
  <div class="fogs" aria-hidden="true"><i></i><i></i></div>

  <section class="scene hero" data-len="{LEN["hero"]}">
    <span class="veil" aria-hidden="true"></span>
    <div class="opening">
      <p class="hero-name wide">David Sokolan</p>
      <h1 class="wide"><span>I build</span> <span>AI agents.</span></h1>
      <p class="hero-lede">This is an agent bot. It starts as a machine. Every part I activate makes it more human, and able to do more. Scroll, and build it with me.</p>
    </div>
    <div class="story">
      <p class="s-line wide k rise" {k(.3, .66, .05, .03)}>I started in sales. I’m a builder now.</p>
      <ol class="track" aria-label="Where I have worked, in order">{track}</ol>
      <p class="s-sub k rise" {k(.55, .66, .04, .03)}>Twelve years of selling technology made me want to know how it works. So I stepped away, learned it from the inside, and built it myself.</p>
    </div>
    <p class="line wide k rise" {k(.69, .82, .05, .04)}>{WORD} machines on the tables around it. Each is a part of AI, waiting to be activated.</p>
    <p class="line wide k rise" {k(.85, .97, .05, .03)}>Each is one of its organs. I take each one out and show you what’s inside.</p>
    <span class="cue" aria-hidden="true"></span>
  </section>
{"".join(part_html(i, p) for i, p in enumerate(PARTS))}
  {table_html()}

  <section class="scene fin" id="agent" data-len="{LEN["fin"]}">
    <div class="card k rise" {k(.03, .2, .04, .03)}>
      <p class="eyebrow">{WORD} parts in</p>
      <h2 class="wide">All {WORD.lower()}, activated.</h2>
      <p class="lede">Head to toe, every part switched on.</p>
    </div>
    <div class="led k rise" {k(.24, .6, .04, .03)}>
      <p class="eyebrow">Where it led</p>
      <h2 class="wide">I started in sales. I build these now.</h2>
      <ul class="proof">
        <li><b>A live agent</b> on a public site, answering real visitors</li>
        <li><b>53 profiles</b> merged into the 28 real customers behind them</li>
        <li><b>One agent</b> giving the same answer from Claude, Slack and Agentforce</li>
        <li><b>11 certifications</b> across AWS, Google and Salesforce</li>
      </ul>
    </div>
    <p class="next k rise" {k(.32, .6, .04, .03)}>I directed every frame of this with Claude and Adobe Firefly. The ideas and the career are mine; the AI did the building.</p>
    <span class="scrim k" {k(.78, None, .1)} aria-hidden="true"></span>
    <p class="thesis wide k rise" {k(.85, None, .07)}>An agent is only as good as what I wire underneath it.<span class="sig">{MK}David Sokolan</span></p>
  </section>
</div>
</div>
</main>

<footer class="foot">
  <div>
    <p class="foot-name wide">{MK}David Sokolan</p>
    <p>I build AI agents. Seattle area. 11 certifications across AWS, Google, and Salesforce.</p>
  </div>
  <div>
    <p><a href="https://github.com/davidsokolan-cpu">David Sokolan on GitHub</a></p>
    <p class="fine">Nobody in these images is a real person. They were generated with Adobe Firefly. Product names belong to their owners.</p>
  </div>
</footer>
<script>
{(SRC / "v17.js").read_text()}
</script>
</body>
</html>
'''

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "index.html").write_text(PAGE)
print("wrote", OUT / "index.html", len(PAGE), "bytes")
