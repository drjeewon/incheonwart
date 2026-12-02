# -*- coding: utf-8 -*-
"""쥐젖·비립종·검버섯·한관종 의도별 제목·핵심답변·섹션 구성."""
from data_other import GROWTH_PRICE_NOTE as GP

SUM = {
    "tag": "쥐젖은 목·겨드랑이·가슴 밑에 말랑하게 매달린 살 돌기로, 저절로 없어지지 않고 옷이나 목걸이에 걸려 불편합니다.",
    "milia": "비립종은 눈가·볼에 생기는 하얗고 단단한 1~2mm 좁쌀로, 각질이 갇힌 것이라 짜도 잘 나오지 않습니다.",
    "sk": "검버섯(지루각화증)은 갈색~흑갈색으로 표면이 거칠고 도톰하게 올라오는 병변으로, 시간이 지나면 커지고 진해지는 경향이 있습니다.",
    "seb": "피지선증식증은 이마·볼·코에 노란빛으로 올라와 가운데가 오목한 돌기로, 피지선 자체가 커진 것이라 짜도 나오지 않습니다.",
    "syr": "한관종은 눈 밑에 살색의 납작한 돌기가 여러 개 모여 생기는 양성 돌기로, 뿌리가 피부 속 진피에 있어 짜도 나오지 않고 겉만 깎으면 다시 올라오기 쉽습니다.",
}
HOW = {
    "tag": "후한의원 인천점은 잘록한 뿌리 두께에 맞춰 레이저 강도를 조절해 제거합니다.",
    "milia": "후한의원 인천점은 얇은 눈가 피부를 최대한 건드리지 않도록 표면을 아주 작게 열어 알갱이만 빼냅니다.",
    "sk": "후한의원 인천점은 두께에 맞춰 층층이 정리해 깔끔하게 떨어지도록 제거합니다.",
    "seb": "후한의원 인천점은 끝에만 열이 나오는 절연 니들(아그네스)로 커진 피지선만 겨냥해 치료합니다.",
    "syr": "후한의원 인천점은 끝에만 열이 나오는 절연 니들(아그네스)로 겉 피부는 아끼고 깊은 뿌리를 겨냥해, 보통 3개월 간격으로 나눠 치료합니다.",
}
PRICE = {
    "tag": GP, "milia": GP, "sk": GP,
    "syr": "한관종 아그네스는 1개 33,000원, 10개 149,000원, 30개 299,000원, 눈 주변 무제한 399,000원, 얼굴 전체 무제한 499,000원입니다.",
    "seb": "피지선증식증 아그네스는 1개 33,000원, 10개 149,000원, 30개 299,000원입니다.",
}
HOOK = {
    "tag": {"": "15개 9.9만 원·무제한 20만 원", "removal": "뿌리까지, 15개 9.9만 원부터", "removal-cost": "15개 이하 99,000원·목 무제한 20만 원",
            "removal-price": "15개 99,000원·몸 무제한 30만 원", "unlimited": "목·얼굴 20만 원, 몸 30만 원", "clinic": "편평사마귀와 구분부터",
            "korean-medicine-clinic": "한의원에서 레이저로 제거", "hospital": "고를 때 확인할 4가지", "removal-dermatology": "한의원 제거 방법·가격 비교"},
    "milia": {"": "15개 9.9만 원·얼굴 무제한 20만 원", "removal": "알갱이만 정확히, 9.9만 원부터", "removal-cost": "15개 이하 99,000원·얼굴 무제한 20만 원",
              "extraction": "집에서 짜면 안 되는 이유", "unlimited": "얼굴 무제한 20만 원", "laser": "레이저와 압출 차이",
              "clinic": "한관종과 구분부터", "removal-dermatology": "한의원 제거 방법·가격 비교", "ophthalmology": "눈꺼풀 비립종 어디서 뺄까"},
    "sk": {"removal": "두께 맞춰 층층이, 9.9만 원부터", "removal-cost": "15개 이하 99,000원·무제한 20만 원",
           "unlimited": "얼굴·손등 20만 원, 몸 30만 원", "removal-dermatology": "한의원 제거 방법·가격 비교"},
    "seb": {"": "아그네스 1개 3.3만 원·10개 14.9만 원", "removal": "커진 피지선만 겨냥, 1개 3.3만 원", "cost": "1개 33,000원·10개 149,000원", "dermatology": "한의원 아그네스 치료 비교"},
    "syr": {"": "눈 주변 무제한 39.9만 원·얼굴 전체 49.9만 원", "removal": "깊은 뿌리를 겨냥하는 아그네스, 10개 14.9만 원", "cost": "1개 3.3만 원·눈 주변 무제한 39.9만 원",
            "dermatology": "한의원 아그네스 치료 비교", "recurrence": "재발이 잦을 때 할 수 있는 것"},
}

def h1_answer(d, intent, D, R):
    """(h1, answer) 반환. R은 '인천 ' 처럼 뒤에 공백 포함 또는 ''."""
    s, how, p = SUM[d], HOW[d], PRICE[d]
    if intent == "":
        return (f"{R}{D}, 무엇인지와 {'치료' if d in ('syr','seb') else '떼는'} 방법·비용을 한 번에 정리했습니다", f"{s} {how} {p}")
    if intent == "removal":
        lead = {"seb": "커진 피지선만 겨냥해 줄입니다", "tag": "뿌리까지 남지 않게 떼는 것이 핵심입니다", "milia": "표면을 작게 열어 알갱이만 빼냅니다",
                "sk": "두께에 맞춰 층층이 정리해야 색이 덜 남습니다", "syr": "겉만 깎지 않고 깊은 뿌리를 겨냥합니다"}[d]
        return (f"{R}{D} 제거, {lead}", f"{s} {how} {p}")
    if intent in ("removal-cost", "cost", "removal-price"):
        if d == "syr":
            return (f"{R}{D} 비용, 1개 33,000원·눈 주변 무제한 399,000원·얼굴 전체 499,000원", f"{p} {how} 섞여 있는 비립종이나 편평사마귀는 15개 이하 99,000원부터 함께 정리할 수 있습니다.")
        if d == "seb":
            return (f"{R}{D} 비용, 1개 33,000원·10개 149,000원·30개 299,000원", f"{p} 10개 미만은 팁 비용 22,000원이 별도입니다. {how}")
        return (f"{R}{D} 제거 비용, 15개 이하 99,000원·부위 무제한 200,000원", f"{p} 몇 개뿐이면 15개 이하 구성이, 한 부위에 많으면 무제한 구성이 부담이 적습니다. {how}")
    if intent == "unlimited":
        return (f"{R}{D} 무제한, 고른 부위 안에서는 개수 상관없이 정리합니다", f"{D} 무제한은 고른 한 부위 안의 병변을 개수 제한 없이 제거하는 구성입니다. 후한의원 인천점 기준 얼굴·양 손등·목·골반 중 1부위 200,000원, 가슴·배·등 상부·등 하부 중 1부위 300,000원이며, 쥐젖·비립종·검버섯이 섞여 있어도 같은 구성으로 함께 정리합니다. {how}")
    if intent == "clinic":
        return (f"{R}{D} 클리닉을 고를 때, 비슷한 돌기와 먼저 구분해 주는지 보세요", f"{s} 얼굴과 목에는 편평사마귀·한관종·쥐젖·비립종이 섞여 있는 경우가 많아, 시술 전에 하나씩 구분해 주는 곳을 고르는 것이 중요합니다. 후한의원 인천점은 원장이 직접 구분한 뒤 병변마다 맞는 방법으로 제거합니다. {p}")
    if intent == "korean-medicine-clinic":
        return (f"{R}{D} 한의원, 원장이 직접 구분하고 레이저로 제거합니다", f"한의원에서도 {D}을 제거합니다. {how} {p}")
    if intent == "hospital":
        return (f"{R}{D} 병원, 가까운 곳 중에서 이 네 가지를 확인하세요", f"{s} 어디서 떼든 다른 돌기와 구분해 주는지, 뿌리까지 정리하는지, 비용 구성이 분명한지, 떼고 난 뒤 관리를 안내하는지를 확인하세요. 후한의원 인천점은 한의원이며 인천터미널역 2번 출구 앞에 있습니다. {p}")
    if intent in ("removal-dermatology", "dermatology"):
        kw = "제거 피부과" if intent == "removal-dermatology" else "피부과"
        return (f"{R}{D} {kw}를 알아보신다면, 한의원에서 하는 방법과 비용도 함께 보세요", f"{D}은 피부과에서도, 한의원에서도 {'치료' if d in ('syr','seb') else '제거'}합니다. 후한의원 인천점은 피부과가 아닌 한의원입니다. {how} {p}")
    if intent == "extraction":
        return (f"{R}{D} 압출, 집에서 짜지 말고 표면을 작게 열어 빼세요", f"{s} 손이나 바늘로 짜면 알갱이는 안 나오고 상처와 색소만 남기 쉽습니다. {how} {p}")
    if intent == "laser":
        return (f"{R}{D} 레이저, 알갱이가 있는 깊이만큼만 여는 것이 핵심입니다", f"{s} 비립종은 레이저나 기구로 표면을 아주 작게 열어 알갱이를 빼내는 것이 기본이고, 깊게 태울 필요가 없습니다. {p}")
    if intent == "ophthalmology":
        return (f"{R}{D} 안과를 찾으셨다면, 눈꺼풀 피부의 비립종은 한의원에서도 뺍니다", f"눈 밑·눈가·눈꺼풀 피부에 생긴 비립종은 후한의원 인천점에서 보호구를 쓰고 표면을 아주 작게 열어 빼냅니다. 다만 눈꺼풀 안쪽 점막이나 속눈썹 가장자리처럼 눈과 맞닿은 자리는 안과 진료가 필요할 수 있어 상담 때 먼저 확인합니다. {p}")
    if intent == "recurrence":
        return (f"{R}{D} 재발, 남은 뿌리를 다시 겨냥하고 몸 상태도 함께 봅니다", f"{s} 어떤 방법으로도 한 번에 끝나기 어려워 재발할 수 있고, 후한의원 인천점은 남은 뿌리를 아그네스로 다시 겨냥하며 재발이 잦으면 피로·수면·소화 상태를 함께 봅니다. 보통 3개월 간격으로 진행합니다.")
    raise KeyError(intent)

# 섹션 구성 (data_other의 TAG/MILIA/SK/SYR 키) + 추가로 쓸 편평사마귀 섹션('F:키')
SECS = {
    "tag": {"": ["what", "how", "cost", "after"], "removal": ["how", "where", "after", "why"], "removal-cost": ["cost", "how", "after"],
            "removal-price": ["cost", "where", "how"], "unlimited": ["cost", "why", "after"], "clinic": ["what", "F:lookalike", "how", "cost"],
            "korean-medicine-clinic": ["how", "what", "cost", "after"], "hospital": ["where", "how", "cost", "after"],
            "removal-dermatology": ["how", "where", "cost", "F:lookalike"]},
    "milia": {"": ["what", "how", "vs_syr", "cost", "after"], "removal": ["how", "laser", "eye", "after"], "removal-cost": ["cost", "how", "vs_syr"],
              "extraction": ["how", "what", "after", "cost"], "unlimited": ["cost", "vs_syr", "after"], "laser": ["laser", "how", "after", "cost"],
              "clinic": ["vs_syr", "what", "how", "cost"], "removal-dermatology": ["how", "eye", "cost", "vs_syr"], "ophthalmology": ["eye", "how", "after", "cost"]},
    "sk": {"removal": ["how", "check", "after", "what"], "removal-cost": ["cost", "how", "check"], "unlimited": ["cost", "what", "after"],
           "removal-dermatology": ["check", "how", "cost", "after"]},
    "seb": {"": ["what", "vs", "how", "cost", "after"], "removal": ["how", "vs", "after", "cost"], "cost": ["cost", "how", "after"], "dermatology": ["how", "vs", "cost", "after"]},
    "syr": {"": ["what", "how", "co2", "downtime", "cost"], "removal": ["how", "co2", "downtime", "check"], "cost": ["cost", "how", "downtime"],
            "dermatology": ["how", "check", "co2", "cost"], "recurrence": ["recur", "co2", "how", "downtime"]},
}
FAQS = {
    "tag": ["price", "thread", "large", "recur", "wash", "derm"],
    "milia": ["price", "squeeze", "syr", "makeup", "recur", "eye"],
    "sk": ["price", "once", "mark", "hand", "cancer"],
    "seb": ["price", "times", "acne", "squeeze", "recur", "downtime"],
    "syr": ["price", "times", "downtime", "recur", "co2", "derm"],
}
