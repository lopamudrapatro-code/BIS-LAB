# -*- coding: utf-8 -*-


import numpy as np
import matplotlib.pyplot as plt
from skimage import data, util
from scipy.ndimage import median_filter


image = data.camera()


image = image.astype(float) / 255.0


iterations = 5
noise_level = 0.08


noisy_image = util.random_noise(
    image, mode='s&p', amount=noise_level
)


cells = noisy_image.copy()


def mse(original, processed):
    return np.mean((original - processed) ** 2)


for i in range(iterations):

    # Each pixel uses its 3x3 neighbourhood
    # All pixels update simultaneously
    new_cells = median_filter(cells, size=3)

    cells = new_cells.copy()

    print("Iteration:", i + 1,
          "MSE:", round(mse(image, cells), 5))


plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(image, cmap='gray')
plt.title("Original Image")
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(noisy_image, cmap='gray')
plt.title("Noisy Image")
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(cells, cmap='gray')
plt.title("Denoised Image")
plt.axis('off')

plt.tight_layout()
plt.show()

# 7. Output best solution
print("\nFinal MSE:", round(mse(image, cells), 5))
print("Image denoising completed.")
