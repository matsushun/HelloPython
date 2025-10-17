import random

def janken():
    return random.randint(0, 2)

def hand_to_str(hand):
    return ["グー", "チョキ", "パー"][hand]

def determine_winner(hands):
    # handsは全プレイヤーの手（0〜2のリスト）
    unique_hands = set(hands)
    # 3種類全て出ていたら引き分け
    if len(unique_hands) == 3:
        return None  # 引き分け

    # 2種類の場合はどちらが勝ちか判定
    # 勝つ手の組み合わせ: グー(0) > チョキ(1), チョキ(1) > パー(2), パー(2) > グー(0)
    # 例えばunique_handsが {0,1}ならグーが勝ち
    if len(unique_hands) == 2:
        if 0 in unique_hands and 1 in unique_hands:
            return 0  # グー勝ち
        if 1 in unique_hands and 2 in unique_hands:
            return 1  # チョキ勝ち
        if 0 in unique_hands and 2 in unique_hands:
            return 2  # パー勝ち

    # 1種類だけの場合（みんな同じ手）は引き分け
    return None

def three_rounds_multi(players=3):
    scores = [0] * players

    for round_num in range(1, 4):
        hands = [janken() for _ in range(players)]
        print(f"第{round_num}回戦:")
        for i, hand in enumerate(hands, 1):
            print(f"  プレイヤー{i}の手：{hand_to_str(hand)}")

        winner_hand = determine_winner(hands)
        if winner_hand is None:
            print("  → 引き分け\n")
            continue

        # 勝った手を出したプレイヤーに1点加算
        for i, hand in enumerate(hands):
            if hand == winner_hand:
                scores[i] += 1

        print(f"  → 勝ち手は「{hand_to_str(winner_hand)}」のプレイヤーです\n")

    print("最終結果：")
    for i, score in enumerate(scores, 1):
        print(f"プレイヤー{i}の勝ち数: {score}")

    max_score = max(scores)
    winners = [i+1 for i, score in enumerate(scores) if score == max_score]

    if len(winners) == 1:
        print(f"勝者はプレイヤー{winners[0]}です！")
    else:
        print(f"引き分け！勝者はプレイヤー{', '.join(map(str, winners))}です。")

if __name__ == "__main__":
    three_rounds_multi(players=4)
