"""mldata: таблицы и ML-операции, с загрузкой подмодулей по необходимости."""

from importlib import import_module as _import_module

__version__ = "0.1.0"

_EXPORTS = {
    "ExperimentConfig": "config",
    "TableDataset": "dataset",
    "stream_csv": "dataset",
    "minmax_scale_naive": "ops",
    "minmax_scale_vectorized": "ops",
    "standardize_naive": "ops",
    "standardize_vectorized": "ops",
    "relu_naive": "ops",
    "relu_vectorized": "ops",
    "euclidean_distance_naive": "ops",
    "euclidean_distance_vectorized": "ops",
    "weighted_sum_naive": "ops",
    "weighted_sum_vectorized": "ops",
    "describe": "stats",
}
__all__ = list(_EXPORTS)


def __getattr__(name):
    """Сохраняет прежние импорты, не загружая pandas для независимой linalg."""
    module_name = _EXPORTS.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(_import_module(f"{__name__}.{module_name}"), name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(globals()) | set(__all__))
