import argparse
import random
from pathlib import Path

try:
    from PIL import Image, ImageEnhance, ImageStat
except ImportError as error:
    raise SystemExit("Pillow is required. Install it with: python -m pip install Pillow") from error


def image_metrics(image):
    luminance = ImageStat.Stat(image.convert("L"))
    histogram = image.histogram()
    pixel_values = image.width * image.height * 3
    clipped_pixels = sum(histogram[index] for index in (0, 255, 256, 511, 512, 767))

    return luminance.mean[0], luminance.stddev[0], clipped_pixels / pixel_values


def fitness(factor, image, original_metrics):
    enhanced = ImageEnhance.Contrast(image).enhance(factor)
    brightness, contrast, clipped_fraction = image_metrics(enhanced)
    original_brightness, original_contrast, original_clipped_fraction = original_metrics

    contrast_gain = (contrast - original_contrast) / 255
    brightness_drift = abs(brightness - original_brightness) / 255
    additional_clipping = max(0, clipped_fraction - original_clipped_fraction)

    return -contrast_gain + 10 * brightness_drift + 2 * additional_clipping


def cuckoo_search(image, iterations=50):
    nest_count = 20
    discovery_probability = 0.25
    step_size = 0.2
    lower_bound = 0.5
    upper_bound = 2.5
    original_metrics = image_metrics(image)

    nests = [random.uniform(lower_bound, upper_bound) for _ in range(nest_count)]
    nests[0] = 1.0
    best_nest = min(nests, key=lambda factor: fitness(factor, image, original_metrics))
    best_cost = fitness(best_nest, image, original_metrics)

    for iteration in range(iterations):
        for index in range(nest_count):
            step = random.gauss(0, 1)
            new_nest = nests[index] + step_size * step
            new_nest = max(lower_bound, min(upper_bound, new_nest))
            target = random.randrange(nest_count)

            if fitness(new_nest, image, original_metrics) < fitness(nests[target], image, original_metrics):
                nests[target] = new_nest

        for index in range(nest_count):
            if random.random() < discovery_probability:
                nests[index] = random.uniform(lower_bound, upper_bound)

        current_best = min(nests, key=lambda factor: fitness(factor, image, original_metrics))
        current_cost = fitness(current_best, image, original_metrics)
        if current_cost < best_cost:
            best_nest, best_cost = current_best, current_cost

        if (iteration + 1) % 10 == 0:
            print("Iterations completed:", iteration + 1)
            print("Best contrast factor:", round(best_nest, 4))
            print("Enhancement cost:", round(best_cost, 6))
            print("-" * 40)

    return best_nest, best_cost


def main():
    parser = argparse.ArgumentParser(
        description="Optimize image contrast while keeping average brightness natural."
    )
    parser.add_argument("image", type=Path, help="Path to the input image")
    parser.add_argument("-o", "--output", type=Path, help="Output image path")
    args = parser.parse_args()

    with Image.open(args.image) as source:
        image = source.convert("RGB")

    best_factor, _ = cuckoo_search(image)
    enhanced = ImageEnhance.Contrast(image).enhance(best_factor)
    output_path = args.output or args.image.with_name(f"{args.image.stem}_enhanced{args.image.suffix}")
    enhanced.save(output_path)

    print("\nFINAL RESULT")
    print("Best contrast factor:", round(best_factor, 4))
    print("Output image:", output_path)


if __name__ == "__main__":
    main()
