"""
띠별 운세 유틸리티
"""

# 12띠 정보
ZODIAC_INFO = {
    "rat": {
        "korean": "쥐띠", "emoji": "🐭", "english": "Rat",
        "years_mod": 0,  # 1900년이 쥐띠 → year % 12 == 4
        "element": "수", "yin_yang": "양",
        "years_example": [1900, 1912, 1924, 1936, 1948, 1960, 1972, 1984, 1996, 2008, 2020],
        "personality": "쥐띠는 영리하고 재치가 넘치며 적응력이 뛰어납니다. 사교적이고 카리스마가 있어 사람들을 끌어당기는 매력이 있습니다. 계획을 잘 세우고 기회를 포착하는 능력이 탁월합니다.",
        "strengths": ["영리함", "적응력", "사교성", "기회 포착력", "재치"],
        "weaknesses": ["우유부단", "소심함", "지나친 계산", "비밀주의"],
        "lucky_numbers": [2, 3],
        "lucky_colors": ["파란색", "금색", "초록색"],
        "lucky_direction": "북쪽",
        "career": "비즈니스, 금융, 작가, 정치인, 연구원",
        "compatible": ["용띠", "원숭이띠", "소띠"],
        "incompatible": ["말띠", "양띠"],
        "current_fortune": "2027년 정미년은 쥐띠에게 새로운 인연과 협력의 해입니다. 미토와 정화의 기운이 쥐띠의 수 기운과 만나 조화를 이루며, 특히 상반기에 사람 인연으로 인한 기회가 열립니다. 성급한 판단보다 주변 조언을 귀 기울여 들으면 뜻밖의 성과를 얻을 수 있습니다.",
    },
    "ox": {
        "korean": "소띠", "emoji": "🐂", "english": "Ox",
        "years_mod": 1,
        "element": "토", "yin_yang": "음",
        "years_example": [1901, 1913, 1925, 1937, 1949, 1961, 1973, 1985, 1997, 2009, 2021],
        "personality": "소띠는 성실하고 인내심이 강하며 믿음직스럽습니다. 한번 목표를 정하면 끝까지 밀고 나가는 끈기와 책임감이 있습니다. 조용하지만 강한 내면을 가지고 있습니다.",
        "strengths": ["성실함", "인내심", "책임감", "신뢰성", "끈기"],
        "weaknesses": ["완고함", "변화 거부", "고집", "표현 부족"],
        "lucky_numbers": [1, 4],
        "lucky_colors": ["흰색", "노란색", "초록색"],
        "lucky_direction": "북동쪽",
        "career": "농업, 의학, 법률, 엔지니어링, 예술",
        "compatible": ["쥐띠", "닭띠", "뱀띠"],
        "incompatible": ["양띠", "말띠", "개띠"],
        "current_fortune": "2027년 정미년은 소띠에게 차분한 결실의 해입니다. 미토와 축토가 만나 단단한 기반 위에 안정이 흐르며, 지난해 쌓아온 노력이 서서히 결실을 맺습니다. 서두르지 않고 꾸준함을 유지하면 하반기에 만족스러운 결과를 얻습니다.",
    },
    "tiger": {
        "korean": "호랑이띠", "emoji": "🐯", "english": "Tiger",
        "years_mod": 2,
        "element": "목", "yin_yang": "양",
        "years_example": [1902, 1914, 1926, 1938, 1950, 1962, 1974, 1986, 1998, 2010, 2022],
        "personality": "호랑이띠는 용감하고 카리스마 넘치며 독립심이 강합니다. 열정적이고 경쟁심이 강해 어떤 일에서든 최선을 다합니다. 리더십이 뛰어나고 정의감이 강합니다.",
        "strengths": ["용감함", "리더십", "열정", "독립심", "정의감"],
        "weaknesses": ["성급함", "고집", "과도한 자신감", "지나친 경쟁심"],
        "lucky_numbers": [1, 3, 4],
        "lucky_colors": ["파란색", "회색", "주황색"],
        "lucky_direction": "동쪽",
        "career": "군인, 경찰, 정치인, 사업가, 운동선수",
        "compatible": ["말띠", "개띠", "돼지띠"],
        "incompatible": ["원숭이띠", "뱀띠"],
        "current_fortune": "2027년 정미년은 호랑이띠에게 활동의 폭을 넓히는 해입니다. 정화가 호랑이띠의 목 기운을 살려 창의적인 아이디어가 빛나며, 새로운 분야의 학습이나 도전에 유리합니다. 다만 미토의 신중함을 더해 계획을 세우면 더 큰 성과가 가능합니다.",
    },
    "rabbit": {
        "korean": "토끼띠", "emoji": "🐰", "english": "Rabbit",
        "years_mod": 3,
        "element": "목", "yin_yang": "음",
        "years_example": [1903, 1915, 1927, 1939, 1951, 1963, 1975, 1987, 1999, 2011, 2023],
        "personality": "토끼띠는 온화하고 섬세하며 예술적 감각이 뛰어납니다. 사교성이 좋고 타인을 배려하는 마음이 깊습니다. 직관력이 뛰어나고 기회를 잘 포착합니다.",
        "strengths": ["섬세함", "사교성", "예술성", "직관력", "배려심"],
        "weaknesses": ["우유부단", "소심함", "감정 기복", "회피적"],
        "lucky_numbers": [3, 4, 9],
        "lucky_colors": ["빨간색", "분홍색", "보라색", "파란색"],
        "lucky_direction": "동쪽",
        "career": "외교관, 작가, 디자이너, 상담사, 예술가",
        "compatible": ["양띠", "돼지띠", "개띠"],
        "incompatible": ["닭띠", "용띠"],
        "current_fortune": "2027년 정미년은 토끼띠에게 편안한 성장의 해입니다. 미토와 묘목이 조화롭게 어우러져 마음이 안정되고, 주변 사람들과의 관계가 부드러워집니다. 평소 미뤄왔던 자기계발을 시작하기 좋은 시기이며, 연애운도 무난하게 흐릅니다.",
    },
    "dragon": {
        "korean": "용띠", "emoji": "🐲", "english": "Dragon",
        "years_mod": 4,
        "element": "토", "yin_yang": "양",
        "years_example": [1904, 1916, 1928, 1940, 1952, 1964, 1976, 1988, 2000, 2012, 2024],
        "personality": "용띠는 카리스마 넘치고 자신감이 강하며 야망이 큽니다. 타고난 리더로 사람들을 이끄는 능력이 탁월합니다. 혁신적이고 창의적이며 큰 꿈을 꿉니다.",
        "strengths": ["카리스마", "자신감", "리더십", "창의성", "야망"],
        "weaknesses": ["자만", "고집", "참을성 부족", "완벽주의"],
        "lucky_numbers": [1, 6, 7],
        "lucky_colors": ["금색", "은색", "노란색", "회색"],
        "lucky_direction": "동쪽, 북쪽",
        "career": "CEO, 정치인, 예술가, 군인, 방송인",
        "compatible": ["쥐띠", "원숭이띠", "닭띠"],
        "incompatible": ["개띠", "토끼띠"],
        "current_fortune": "2027년 정미년은 용띠에게 실속을 채우는 해입니다. 화려한 승부수보다 차근차근 체력을 다지는 접근이 유리하며, 미토의 묵직함이 용띠의 추진력을 받쳐줍니다. 건강 관리와 재무 계획을 함께 점검하면 안정적인 한 해가 됩니다.",
    },
    "snake": {
        "korean": "뱀띠", "emoji": "🐍", "english": "Snake",
        "years_mod": 5,
        "element": "화", "yin_yang": "음",
        "years_example": [1905, 1917, 1929, 1941, 1953, 1965, 1977, 1989, 2001, 2013, 2025],
        "personality": "뱀띠는 지혜롭고 신중하며 직관력이 뛰어납니다. 깊은 생각과 통찰력을 가지고 있어 문제 해결 능력이 뛰어납니다. 우아하고 매력적이며 비밀스러운 면이 있습니다.",
        "strengths": ["지혜", "직관력", "신중함", "통찰력", "우아함"],
        "weaknesses": ["의심", "비밀주의", "질투심", "완고함"],
        "lucky_numbers": [2, 8, 9],
        "lucky_colors": ["빨간색", "밝은 노란색", "검은색"],
        "lucky_direction": "남쪽",
        "career": "철학자, 심리학자, 점성술사, 작가, 재정 전문가",
        "compatible": ["소띠", "닭띠"],
        "incompatible": ["호랑이띠", "돼지띠"],
        "current_fortune": "2027년 정미년은 뱀띠에게 지혜를 발휘할 해입니다. 정화와 사화가 서로 응답해 직관이 예리해지고, 판단력이 한층 명확해집니다. 다만 고집보다 유연함을 선택할 때 인간관계가 풀리고 상반기의 기회가 하반기의 결실로 이어집니다.",
    },
    "horse": {
        "korean": "말띠", "emoji": "🐴", "english": "Horse",
        "years_mod": 6,
        "element": "화", "yin_yang": "양",
        "years_example": [1906, 1918, 1930, 1942, 1954, 1966, 1978, 1990, 2002, 2014, 2026],
        "personality": "말띠는 활동적이고 자유를 사랑하며 열정이 넘칩니다. 독립적이고 자신감이 강하며 어떤 환경에서도 빠르게 적응합니다. 유머 감각이 뛰어나고 사교적입니다.",
        "strengths": ["활동성", "열정", "자유로움", "적응력", "유머"],
        "weaknesses": ["인내 부족", "변덕", "충동성", "자기중심적"],
        "lucky_numbers": [2, 3, 7],
        "lucky_colors": ["노란색", "초록색", "빨간색"],
        "lucky_direction": "남쪽",
        "career": "스포츠, 여행, 영업, 정치, 언론",
        "compatible": ["호랑이띠", "양띠", "개띠"],
        "incompatible": ["쥐띠", "소띠"],
        "current_fortune": "2027년 정미년은 말띠에게 마음의 안정을 찾는 해입니다. 지난 병오년 본명년의 격동이 지나고 미토의 땅 위에서 불 기운이 부드럽게 가라앉아, 여유와 성찰의 시간이 열립니다. 관계와 재무를 정비하는 한 해로 삼으면 내년에 큰 힘이 됩니다.",
    },
    "sheep": {
        "korean": "양띠", "emoji": "🐑", "english": "Sheep",
        "years_mod": 7,
        "element": "토", "yin_yang": "음",
        "years_example": [1907, 1919, 1931, 1943, 1955, 1967, 1979, 1991, 2003, 2015, 2027],
        "personality": "양띠는 온화하고 친절하며 예술적 감수성이 풍부합니다. 타인에 대한 배려심이 깊고 평화를 사랑합니다. 창의적이고 감성이 풍부하여 예술 분야에서 두각을 나타냅니다.",
        "strengths": ["친절함", "배려심", "창의성", "예술성", "평화로움"],
        "weaknesses": ["우유부단", "의존성", "비관적", "걱정 많음"],
        "lucky_numbers": [2, 7],
        "lucky_colors": ["갈색", "빨간색", "보라색"],
        "lucky_direction": "남쪽",
        "career": "예술가, 음악가, 디자이너, 간호사, 교사",
        "compatible": ["토끼띠", "돼지띠", "말띠"],
        "incompatible": ["소띠", "개띠"],
        "current_fortune": "2027년 정미년은 양띠에게 본명년을 맞이하는 소중한 해입니다. 자신의 해를 막힘 없이 흘려보내기보다 마음을 비우고 새로운 계획을 세우기 좋은 시기이며, 전통적으로 본명년에는 변화와 결심이 함께 옵니다. 건강과 일정 관리에 조금만 신경 쓰면 의미 있는 한 해가 됩니다.",
    },
    "monkey": {
        "korean": "원숭이띠", "emoji": "🐵", "english": "Monkey",
        "years_mod": 8,
        "element": "금", "yin_yang": "양",
        "years_example": [1908, 1920, 1932, 1944, 1956, 1968, 1980, 1992, 2004, 2016, 2028],
        "personality": "원숭이띠는 영리하고 재치 있으며 적응력이 뛰어납니다. 호기심이 강하고 창의적이며 어떤 문제도 기발한 방법으로 해결합니다. 낙천적이고 유머가 넘칩니다.",
        "strengths": ["영리함", "적응력", "창의성", "낙천성", "재치"],
        "weaknesses": ["집중력 부족", "불성실", "자기과신", "변덕"],
        "lucky_numbers": [1, 7, 8],
        "lucky_colors": ["흰색", "파란색", "금색"],
        "lucky_direction": "북쪽, 북서쪽",
        "career": "과학자, 프로그래머, 사업가, 엔지니어, 코미디언",
        "compatible": ["용띠", "쥐띠"],
        "incompatible": ["호랑이띠", "돼지띠"],
        "current_fortune": "2027년 정미년은 원숭이띠에게 재능을 녹여내는 해입니다. 미토가 원숭이띠의 금 기운을 갈고닦아 실력이 표면으로 드러나며, 실무 성과로 인정받기 좋습니다. 화려한 전개보다 성실한 쌓임이 오히려 크게 인식되는 해입니다.",
    },
    "rooster": {
        "korean": "닭띠", "emoji": "🐓", "english": "Rooster",
        "years_mod": 9,
        "element": "금", "yin_yang": "음",
        "years_example": [1909, 1921, 1933, 1945, 1957, 1969, 1981, 1993, 2005, 2017, 2029],
        "personality": "닭띠는 근면하고 꼼꼼하며 성실합니다. 자신에 대한 기준이 높고 완벽을 추구합니다. 직설적이고 솔직하며 자신의 능력에 자신감이 있습니다.",
        "strengths": ["근면함", "꼼꼼함", "솔직함", "자신감", "성실함"],
        "weaknesses": ["완고함", "지나친 비판", "과장", "허영심"],
        "lucky_numbers": [5, 7, 8],
        "lucky_colors": ["금색", "갈색", "노란색"],
        "lucky_direction": "남쪽, 동남쪽",
        "career": "군인, 의사, 요리사, 농부, 교사",
        "compatible": ["소띠", "용띠", "뱀띠"],
        "incompatible": ["토끼띠", "개띠"],
        "current_fortune": "2027년 정미년은 닭띠에게 윤기를 더하는 해입니다. 미토와 유금이 서로를 빛내는 흐름 속에서 꼼꼼함이 강점으로 작용하고, 디테일한 업무나 분석적인 접근에서 성과가 나타납니다. 대인 관계에서의 배려가 운을 더 크게 키웁니다.",
    },
    "dog": {
        "korean": "개띠", "emoji": "🐕", "english": "Dog",
        "years_mod": 10,
        "element": "토", "yin_yang": "양",
        "years_example": [1910, 1922, 1934, 1946, 1958, 1970, 1982, 1994, 2006, 2018, 2030],
        "personality": "개띠는 충성스럽고 정직하며 따뜻한 마음을 가지고 있습니다. 믿음직스럽고 신뢰를 중요시하며 헌신적으로 주변을 돕습니다. 정의감이 강하고 불의를 참지 못합니다.",
        "strengths": ["충성심", "정직함", "헌신", "신뢰성", "정의감"],
        "weaknesses": ["불안감", "고집", "비관적", "완고함"],
        "lucky_numbers": [3, 4, 9],
        "lucky_colors": ["빨간색", "초록색", "보라색"],
        "lucky_direction": "동쪽",
        "career": "경찰, 상담사, 봉사직, 교사, 의사",
        "compatible": ["호랑이띠", "말띠", "토끼띠"],
        "incompatible": ["용띠", "양띠"],
        "current_fortune": "2027년 정미년은 개띠에게 신뢰를 쌓는 해입니다. 미토와 술토가 호응해 맡은 바를 성실히 해내면 주변의 신뢰가 두터워지고, 그것이 곧 기회로 돌아옵니다. 마음 챙김과 건강 관리에 유의하면 안정적이고 든든한 한 해가 됩니다.",
    },
    "pig": {
        "korean": "돼지띠", "emoji": "🐷", "english": "Pig",
        "years_mod": 11,
        "element": "수", "yin_yang": "음",
        "years_example": [1911, 1923, 1935, 1947, 1959, 1971, 1983, 1995, 2007, 2019, 2031],
        "personality": "돼지띠는 순수하고 관대하며 풍요를 상징합니다. 낙천적이고 즐거움을 추구하며 사람들과 어울리기를 좋아합니다. 성실하고 책임감이 있으며 가정을 중시합니다.",
        "strengths": ["관대함", "순수함", "낙천성", "성실함", "가정적"],
        "weaknesses": ["순진함", "게으름", "과도한 소비", "우유부단"],
        "lucky_numbers": [2, 5, 8],
        "lucky_colors": ["노란색", "회색", "갈색", "금색"],
        "lucky_direction": "북동쪽",
        "career": "요리사, 의사, 연예인, 교사, 사업가",
        "compatible": ["호랑이띠", "토끼띠", "양띠"],
        "incompatible": ["뱀띠", "원숭이띠"],
        "current_fortune": "2027년 정미년은 돼지띠에게 흐름을 즐기는 해입니다. 정화가 돼지띠의 수 기운을 따뜻하게 데워 마음이 개방되고, 사람들과 어울리며 얻는 행운이 커집니다. 재무 계획만 성실하게 지키면 즐거움과 성과가 함께하는 해가 됩니다.",
    },
}

# year % 12 → zodiac key 매핑 (1900년 = 쥐띠, 1900 % 12 = 4)
YEAR_TO_ZODIAC_KEY = {
    4: "rat", 5: "ox", 6: "tiger", 7: "rabbit",
    8: "dragon", 9: "snake", 10: "horse", 11: "sheep",
    0: "monkey", 1: "rooster", 2: "dog", 3: "pig"
}


def get_zodiac_by_year(year: int) -> dict:
    """출생연도로 띠 정보 반환"""
    key = YEAR_TO_ZODIAC_KEY.get(year % 12)
    if key:
        return {"key": key, **ZODIAC_INFO[key]}
    return None


def get_zodiac_by_key(key: str) -> dict:
    """띠 키로 정보 반환"""
    info = ZODIAC_INFO.get(key.lower())
    if info:
        return {"key": key.lower(), **info}
    return None


def get_all_zodiacs() -> list:
    """12띠 전체 목록 반환"""
    order = ["rat", "ox", "tiger", "rabbit", "dragon", "snake",
             "horse", "sheep", "monkey", "rooster", "dog", "pig"]
    return [{"key": k, **ZODIAC_INFO[k]} for k in order]


def get_year_fortune(year: int) -> dict:
    """
    특정 출생연도의 운세 정보 반환
    """
    from datetime import datetime
    current_year = datetime.now().year
    age_korean = current_year - year + 1  # 한국 나이
    age_western = current_year - year      # 만 나이

    zodiac = get_zodiac_by_year(year)

    # 간지 계산 (saju_logic 없이 간단 구현)
    stems = ["갑", "을", "병", "정", "무",
             "기", "경", "신", "임", "계"]
    branches = ["자", "축", "인", "묘", "진", "사",
                "오", "미", "신", "유", "술", "해"]
    stem = stems[(year - 4) % 10]
    branch = branches[(year - 4) % 12]
    birth_ganji = f"{stem} {branch}년"

    return {
        "year": year,
        "birth_ganji": birth_ganji,
        "age_korean": age_korean,
        "age_western": age_western,
        "zodiac": zodiac,
    }


# 한글 띠 이름 → zodiac key 매핑 (compat 내부링크용)
KOREAN_TO_KEY_MAP = {info["korean"].replace("띠", ""): key for key, info in ZODIAC_INFO.items()}
