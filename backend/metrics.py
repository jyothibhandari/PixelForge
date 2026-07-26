from prometheus_client import Counter, Histogram

generation_count = Counter(
    "pixelforge_generations_total",
    "Total image generations",
)


moderation_counter = Counter(
    "pixelforge_moderation_total",
    "Prompt moderation results",
    ["verdict"],
)


generation_latency = Histogram(
    "pixelforge_generation_latency_seconds",
    "Generation latency",
)


image_cost = Counter(
    "pixelforge_image_cost_total",
    "Total image cost",
)
