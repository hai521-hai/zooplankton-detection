# image_enhancer.py
import cv2
import numpy as np
import random


class ThreeLevelEnhancer:
    """
    三级图像增强方法（与训练时一致）
    第1级: 选择性去模糊
    第2级: CLAHE局部对比度增强
    第3级: 可选模拟模糊（用于测试鲁棒性）
    """

    def __init__(self, blur_threshold=100.0, enable_level3=False, level3_prob=0.3):
        self.blur_threshold = blur_threshold
        self.enable_level3 = enable_level3
        self.level3_prob = level3_prob

    def detect_blur(self, image):
        """快速模糊检测"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        variance = cv2.Laplacian(gray, cv2.CV_64F).var()
        return variance, variance < self.blur_threshold

    def level1_selective_deblur(self, image):
        """第1级：选择性去模糊"""
        variance, is_blurry = self.detect_blur(image)
        if is_blurry:
            kernel = np.array([[-1, -1, -1],
                               [-1, 9, -1],
                               [-1, -1, -1]])
            return cv2.filter2D(image, -1, kernel)
        return image

    def level2_clahe(self, image):
        """第2级：CLAHE局部对比度增强"""
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l_enhanced = clahe.apply(l)
        lab_enhanced = cv2.merge([l_enhanced, a, b])
        return cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)

    def level3_simulate_blur(self, image):
        """第3级：模拟模糊（可选，用于测试）"""
        if self.enable_level3 and random.random() < self.level3_prob:
            ksize = random.choice([3, 5, 7])
            return cv2.GaussianBlur(image, (ksize, ksize), 0)
        return image

    def enhance(self, image):
        """应用1-2级增强（推理时默认使用）"""
        img = self.level1_selective_deblur(image)
        img = self.level2_clahe(img)
        img = self.level3_simulate_blur(img)
        return img