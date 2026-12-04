import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """
    a, b: 1-D vectors of equal length.

    Returns:
        the cosine of the angle between a and b, or 0.0 if either has
        zero length.
    """
    # TODO: Dot product divided by the product of the norms.
    length_a = np.sqrt(np.dot(a, a))
    length_b = np.sqrt(np.dot(b, b))
    cos = 0.0
    if(length_a==0 or length_b==0):
        return cos
    else:
        cos = np.dot(a,b) / (length_a * length_b)
    return cos
