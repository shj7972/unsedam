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
NEWYEAR_ENABLED = os.getenv("NEWYEAR_ENABLED", "true").lower() in ("true", "1", "yes", "on")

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


def should_show_nav() -> bool:
    """
    내비게이션 노출 기간: 11/15 ~ 익년 2/15.
    2027 새해 운세는 2026-11-15부터 2027-02-15까지 노출.
    """
    today = datetime.now()
    start = datetime(today.year, 11, 15)
    end = datetime(today.year + 1, 2, 15)
    return start <= today <= end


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
