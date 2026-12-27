"""
2027 정미년 새해 운세 유틸리티
허브/띠별/개인화 페이지 공용 로직
"""
import os
from datetime import datetime
from functools import lru_cache
from typing import Dict, List, Any, Optional

from utils.page_config import PAGE_NAMES

NEWYEAR_YEAR = 2027
NEWYEAR_LASTMOD = "2026-12-27"
NEWYEAR_ENABLED = os.getenv("NEWYEAR_ENABLED", "true").lower() in ("true", "1", "yes", "on")
# 2027년 정미년 삼재띠 (2025 들삼재 -> 2026 눌삼재 -> 2027 날삼재)
SAMJAE_ZODIACS_2027 = ("pig", "rabbit", "sheep")

ZODIAC_ORDER = [
    "rat", "ox", "tiger", "rabbit", "dragon", "snake",
    "horse", "sheep", "monkey", "rooster", "dog", "pig"
]

ZODIAC_EMOJI = {
    "rat": "🐭", "ox": "🐂", "tiger": "🐯", "rabbit": "🐰",
    "dragon": "🐲", "snake": "🐍", "horse": "🐴", "sheep": "🐑",
    "monkey": "🐵", "rooster": "🐓", "dog": "🐕", "pig": "🐷"
}

# 대표 연도 빠른찾기 테이블 (1900~2028)
_YEAR_TO_ZODIAC_KEY = {
    4: "rat", 5: "ox", 6: "tiger", 7: "rabbit",
    8: "dragon", 9: "snake", 10: "horse", 11: "sheep",
    0: "monkey", 1: "rooster", 2: "dog", 3: "pig"
}


def _zodiac_key_for_year(year: int) -> str:
    return _YEAR_TO_ZODIAC_KEY.get(year % 12, "rat")


def get_year_ganji(year: int) -> tuple:
    """saju_logic.get_year_ganji() 대신 안전하게 재구현."""
    idx = (year - 4) % 60
    stems = ["갑", "을", "병", "정", "무", "기", "경", "신", "임", "계"]
    branches = ["자", "축", "인", "묘", "진", "사", "오", "미", "신", "유", "술", "해"]
    return stems[idx % 10], branches[idx % 12]


def ganji_ko(year: int) -> str:
    """연도 -> '정미' 같은 한글 간지 반환."""
    s, b = get_year_ganji(year)
    return f"{s}{b}"


def verify_year_ganji(year: int, expected: str) -> bool:
    return ganji_ko(year) == expected


def should_show_nav(today: Optional[datetime] = None) -> bool:
    """
    내비게이션 노출 기간: 매년 11/15 ~ 익년 2/15.
    연도가 바뀌는 1/1 ~ 2/15 구간도 정상 노출되도록 월·일 기준으로 판정.
    """
    if today is None:
        today = datetime.now()
    m, d = today.month, today.day
    return (m == 11 and d >= 15) or m == 12 or m == 1 or (m == 2 and d <= 15)


def _load_content_module():
    """utils/newyear_content_2027.py 를 try/except ImportError로 로드."""
    try:
        import utils.newyear_content_2027 as content
        return content
    except ImportError:
        return None


@lru_cache(maxsize=1)
def _content() -> Optional[Any]:
    return _load_content_module()


def _ensure_keys() -> Dict[str, Any]:
    """콘텐츠 모듈이 없거나 불완전해도 빈 fallback dict 반환."""
    content = _content()
    if content is None:
        return {}
    # 필요한 모든 키가 존재하면 그대로, 없으면 안전한 기본값
    fallback = {
        "NEWYEAR_YEAR": NEWYEAR_YEAR,
        "YEAR_GANJI_KO": ganji_ko(NEWYEAR_YEAR),
        "YEAR_SUMMARY": "",
        "YEAR_KEYWORDS": [],
        "ZODIAC_CONTENT": {},
        "MONTHLY_HIGHLIGHTS": [""] * 12,
    }
    result = {}
    for key, default in fallback.items():
        val = getattr(content, key, default)
        if key == "ZODIAC_CONTENT" and not val:
            val = default
        result[key] = val
    return result


def get_year_summary() -> str:
    return _ensure_keys().get("YEAR_SUMMARY", "")


def get_year_keywords() -> List[str]:
    return _ensure_keys().get("YEAR_KEYWORDS", [])


def get_zodiac_content(key: str) -> Optional[Dict[str, Any]]:
    content = _ensure_keys().get("ZODIAC_CONTENT", {})
    if not content:
        return None
    data = content.get(key)
    if not data:
        return None
    # emoji/key 보강
    data = dict(data)
    data.setdefault("key", key)
    data.setdefault("emoji", ZODIAC_EMOJI.get(key, ""))
    return data


def get_all_zodiac_content() -> List[Dict[str, Any]]:
    result = []
    for key in ZODIAC_ORDER:
        data = get_zodiac_content(key)
        if data:
            result.append(data)
        else:
            result.append({
                "key": key,
                "name": f"{key}띠",
                "emoji": ZODIAC_EMOJI.get(key, ""),
                "total": "",
            })
    return result


def get_monthly_highlights() -> List[str]:
    highlights = _ensure_keys().get("MONTHLY_HIGHLIGHTS", [])
    if len(highlights) < 12:
        highlights = highlights + [""] * (12 - len(highlights))
    return highlights[:12]


def get_zodiac_summary(key: str) -> str:
    data = get_zodiac_content(key)
    if data:
        return data.get("total") or data.get("summary", "")
    return ""


def get_ten_god_for_year(day_stem_idx: int, year: int = NEWYEAR_YEAR) -> str:
    """
    일간 천간 인덱스(0~9)와 대상 연도 천간 인덱스로 십신 반환.
    saju_logic.get_ten_god 를 직접 재사용하지만, ImportError에 대비해 fallback.
    """
    try:
        from saju_logic import get_ten_god
        year_stem_idx = (year - 4) % 10
        return get_ten_god(day_stem_idx, year_stem_idx)
    except Exception:
        return ""


def build_personal_year_analysis(pillars_data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    세션 pillars_data 기반 개인 2027 세운 분석.
    day_stem_idx가 있으면 십신 계산, 없으면 텍스트 fallback.
    """
    result = {
        "has_data": bool(pillars_data),
        "year": NEWYEAR_YEAR,
        "ganji": ganji_ko(NEWYEAR_YEAR),
        "day_stem": None,
        "day_stem_idx": None,
        "ten_god": "",
        "summary": "",
        "highlight_months": get_monthly_highlights(),
    }
    if not pillars_data:
        return result

    try:
        day_stem_full = pillars_data.get("day_stem") or pillars_data.get("day", {}).get("stem")
        if not day_stem_full:
            return result
        # 천간 추출: "정 (정)" 또는 "정" 형태
        day_stem = day_stem_full.strip().split()[0]
        day_stem = day_stem.replace("甲", "갑").replace("乙", "을").replace("丙", "병") \
                           .replace("丁", "정").replace("戊", "무").replace("己", "기") \
                           .replace("庚", "경").replace("辛", "신").replace("壬", "임").replace("癸", "계")
        stems = ["갑", "을", "병", "정", "무", "기", "경", "신", "임", "계"]
        if day_stem not in stems:
            return result
        day_stem_idx = stems.index(day_stem)
        ten_god = get_ten_god_for_year(day_stem_idx, NEWYEAR_YEAR)
        result.update({
            "day_stem": day_stem,
            "day_stem_idx": day_stem_idx,
            "ten_god": ten_god,
            "summary": _ten_god_summary(ten_god, day_stem),
        })
    except Exception:
        pass
    return result


def _ten_god_summary(ten_god: str, day_stem: str) -> str:
    """십신별 정미년 요약 문구."""
    mapping = {
        "比肩": f"{day_stem}일간으로 2027 정미년은 비견운이 함께합니다. 자기 확신과 경쟁이 동시에 커지는 해이니 협력에 무게를 두면 좋습니다.",
        "劫財": f"{day_stem}일간으로 2027 정미년은 겁재운이 작용합니다. 변화가 많고 지출도 늘 수 있으니 재정 계획을 단단히 세우세요.",
        "食神": f"{day_stem}일간으로 2027 정미년은 식신운이 열립니다. 창의력과 표현력이 돋보이는 해로, 콘텐츠·예술·기획에 유리합니다.",
        "傷官": f"{day_stem}일간으로 2027 정미년은 상관운이 드니다. 자기주장이 강해지지만 주변과 마찰을 피하기 위해 신중한 소통이 필요합니다.",
        "偏財": f"{day_stem}일간으로 2027 정미년은 편재운이 활짝 열립니다. 부수입·투자·외부 기회를 주목하되 무리한 도박은 피하세요.",
        "正財": f"{day_stem}일간으로 2027 정미년은 정재운이 작용합니다. 꾸준한 노력에 대한 보상과 안정적 수입 흐름이 기대됩니다.",
        "偏官": f"{day_stem}일간으로 2027 정미년은 편관운이 찾아옵니다. 도전과 압박이 함께하지만, 이를 극복하면 큰 성장으로 이어집니다.",
        "正官": f"{day_stem}일간으로 2027 정미년은 정관운이 들어섭니다. 질서와 책임 속에서 신뢰를 쌓고 승진·인정의 기회를 잡으세요.",
        "偏印": f"{day_stem}일간으로 2027 정미년은 편인운이 작용합니다. 직감과 학습력이 날카로워지는 해로, 자격증·심화 공부에 유리합니다.",
        "正印": f"{day_stem}일간으로 2027 정미년은 정인운이 함께합니다. 후원자와 배움의 기운이 따르므로 안정 속에서 성장할 수 있습니다.",
    }
    return mapping.get(ten_god, "")


def generate_age_table(start: int = 1960, end: int = 2020) -> List[Dict[str, Any]]:
    """1960~2020 출생연도 -> 띠키, 한국나이, 링크 조립."""
    rows = []
    for year in range(start, end + 1):
        key = _zodiac_key_for_year(year)
        korean_age = NEWYEAR_YEAR - year + 1
        rows.append({
            "year": year,
            "korean_age": korean_age,
            "zodiac_key": key,
            "zodiac_name": f"{ZODIAC_EMOJI.get(key, '')} {_korean_zodiac_name(key)}",
        })
    return rows


def _korean_zodiac_name(key: str) -> str:
    names = {
        "rat": "쥐띠", "ox": "소띠", "tiger": "호랑이띠", "rabbit": "토끼띠",
        "dragon": "용띠", "snake": "뱀띠", "horse": "말띠", "sheep": "양띠",
        "monkey": "원숭이띠", "rooster": "닭띠", "dog": "개띠", "pig": "돼지띠"
    }
    return names.get(key, key)


def get_compatible_pairs(key: str) -> List[Dict[str, str]]:
    """
    기존 zodiac_fortune 호환/불호 리스트를 참조해 /compat 링크 조립.
    """
    try:
        from utils.zodiac_fortune import get_zodiac_by_key, KOREAN_TO_KEY_MAP
    except Exception:
        return []
    zodiac = get_zodiac_by_key(key)
    if not zodiac:
        return []
    pairs = []
    for name in zodiac.get("compatible", []):
        other = KOREAN_TO_KEY_MAP.get(name.replace("띠", ""))
        if other:
            pairs.append({"key": other, "korean": name, "relation": "good"})
    return pairs


def is_samjae_zodiac(key: str) -> bool:
    """2027년 정미년 삼재띠(돼지·토끼·양, 날삼재) 여부 반환."""
    return key in SAMJAE_ZODIACS_2027


def get_adjacent_zodiacs(key: str) -> tuple:
    """이전 띠와 다음 띠 정보를 반환해 띠별 페이지 간 내부 회유를 돕습니다."""
    if key not in ZODIAC_ORDER:
        return None, None
    idx = ZODIAC_ORDER.index(key)
    prev_key = ZODIAC_ORDER[(idx - 1) % len(ZODIAC_ORDER)]
    next_key = ZODIAC_ORDER[(idx + 1) % len(ZODIAC_ORDER)]
    return (
        {"key": prev_key, "name": _korean_zodiac_name(prev_key), "emoji": ZODIAC_EMOJI.get(prev_key, "")},
        {"key": next_key, "name": _korean_zodiac_name(next_key), "emoji": ZODIAC_EMOJI.get(next_key, "")},
    )


def get_samjae_zodiac_links(exclude_key: Optional[str] = None) -> List[Dict[str, str]]:
    """2027년 날삼재 3띠(돼지·토끼·양) 링크 목록 반환."""
    result = []
    for k in SAMJAE_ZODIACS_2027:
        if k == exclude_key:
            continue
        result.append({
            "key": k,
            "name": _korean_zodiac_name(k),
            "emoji": ZODIAC_EMOJI.get(k, ""),
        })
    return result


def get_newyear_faqs() -> List[Dict[str, str]]:
    """
    2027 신년운세 허브 본문 및 FAQPage JSON-LD 단일 소스.
    구조화 데이터와 실제 화면 본문이 100% 일치하도록 이 함수를 공용으로 사용합니다.
    """
    return [
        {
            "question": "2027년 신년운세는 언제부터 보나요?",
            "answer": (
                "명리학에서 한 해의 세운은 절기상 입춘(2027년 2월 4일)을 기점으로 정미년 기운으로 바뀐다고 봅니다. "
                "다만 한 해 계획을 세우기 위해 연말(12월)이나 양력 새해·설날 전후에 미리 2027 신년운세를 확인하고 "
                "재물·건강·이직 흐름을 준비하는 것이 일반적입니다."
            ),
        },
        {
            "question": "2027년 정미년 삼재띠는 어느 띠인가요?",
            "answer": (
                "2027년 정미년의 삼재띠는 돼지띠·토끼띠·양띠입니다. "
                "세 띠는 2025년 들삼재, 2026년 눌삼재를 지나 2027년에 삼재의 마지막 해인 날삼재를 맞습니다. "
                "날삼재는 삼재가 마무리되며 빠져나가는 시기이므로, 큰 계약이나 투자 전 한 번 더 점검하고 "
                "건강과 지출을 차분히 관리하는 것이 좋습니다."
            ),
        },
        {
            "question": "띠 기준은 입춘인가요, 설날(음력 1월 1일)인가요?",
            "answer": (
                "사주명리학에서는 24절기의 첫 절기인 입춘(보통 양력 2월 4일 전후)을 기준으로 띠와 연주를 나누고, "
                "일상 관습에서는 음력 1월 1일(설날)을 기준으로 말하는 경우도 많습니다. "
                "양력 1월~2월 초에 태어난 분이라면 출생연도 기준 띠와 함께 입춘 전후 띠 운세를 나란히 참고하시면 더욱 정확합니다."
            ),
        },
        {
            "question": "운세담 2027 신년운세는 어디까지 무료인가요?",
            "answer": (
                "운세담의 2027년 12띠별 신년운세(총운·연애운·재물운·건강운·1~12월 월별 흐름), "
                "출생연도별 띠 찾기, 삼재띠 날삼재 안내, 그리고 메인 페이지의 기본 사주팔자·오늘의 운세·띠 궁합까지 "
                "별도 회원가입이나 로그인, 결제 없이 무료로 바로 확인하실 수 있습니다."
            ),
        },
        {
            "question": "띠별 신년운세와 개인 사주 세운은 어떻게 다른가요?",
            "answer": (
                "띠별 신년운세는 태어난 해의 지지(12띠)와 2027년 정미년의 관계를 바탕으로 한 해의 큰 흐름을 살펴보는 방식입니다. "
                "반면 개인 사주 세운은 태어난 연·월·일·시 여덟 글자(사주팔자)와 정미년의 천간·지지 조화를 함께 분석하므로, "
                "띠별 운세로 큰 방향을 본 뒤 메인 페이지에서 내 사주팔자까지 함께 확인해 보시는 것을 권합니다."
            ),
        },
    ]

