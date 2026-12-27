import numpy as np
def psi(reference, current, bins=10):
    """Calculate finite PSI while safely handling missing values."""

    reference = np.asarray(reference, dtype=float)
    current = np.asarray(current, dtype=float)

    # Remove missing and infinite values
    reference = reference[np.isfinite(reference)]
    current = current[np.isfinite(current)]

    if len(reference) == 0 or len(current) == 0:
        return float("nan")

    # Create bins using reference distribution
    edges = np.histogram_bin_edges(reference, bins=bins)

    # Extend edges to include current values
    edges[0] = min(edges[0], current.min())
    edges[-1] = max(edges[-1], current.max())

    # Calculate histogram counts
    ref_count, _ = np.histogram(reference, bins=edges)
    cur_count, _ = np.histogram(current, bins=edges)

    # Smooth proportions to avoid division by zero
    epsilon = 1e-6

    ref_share = (ref_count + epsilon) / (
        ref_count.sum() + epsilon * len(ref_count)
    )

    cur_share = (cur_count + epsilon) / (
        cur_count.sum() + epsilon * len(cur_count)
    )

    # Calculate PSI
    result = np.sum(
        (cur_share - ref_share) *
        np.log(cur_share / ref_share)
    )

    return float(result)
