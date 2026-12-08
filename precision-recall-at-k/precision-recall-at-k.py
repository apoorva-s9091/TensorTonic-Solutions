def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    top_k=recommended[:k]
    tp=len(set(top_k) & set(relevant))
    precision= tp/k
    recall=tp/len(relevant)
    return [float(precision),float(recall)]
