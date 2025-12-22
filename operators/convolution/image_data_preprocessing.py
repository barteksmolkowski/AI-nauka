"""
sprawdzić jakie jeszcze metody są potrzebne do pełnego image_data_preprocessing
na sam koniec zrobić klasę która wszystko połączy(class image_data_preprocessing)


"""

from abc import ABC, abstractmethod
from typing import List, Tuple

from PIL import Image as PILImage

TypeMatrix = List[List[int]]
TypeIMG = List[List[Tuple[int, int, int]]]

MatrixChannels = Tuple[List[List[int]]]

class __ImageLoader__(ABC):
    @abstractmethod
    def open_image(self, path: str) -> tuple[TypeIMG, int, int]:
        pass

class __ImageToMatrixConverter__(ABC):
    @abstractmethod
    def convert_image_to_matrix(self, path: str) -> MatrixChannels:
        pass

    @abstractmethod
    def separate_channels(self, matrix: TypeIMG) -> MatrixChannels:
        pass

class __MatrixProcessor__(ABC):
    @abstractmethod
    def normalization(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

    @abstractmethod
    def resize(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

class __GrayScaleProcessing__(ABC):
    @staticmethod
    @abstractmethod
    def rgb_to_grayscale(matrix_channels: MatrixChannels) -> TypeMatrix:
        pass

    @staticmethod
    @abstractmethod
    def grayscale_to_rgb(matrix: TypeMatrix) -> TypeIMG:
        pass

class __ConvolutionActions__(ABC):
    @staticmethod
    @abstractmethod
    def convolution_2d(self, matrix: TypeMatrix, filtrs: List[TypeMatrix] = None, dilated: int = 1) -> List[TypeMatrix]:
        pass

    @staticmethod
    @abstractmethod
    def apply_filter_to_channels_or_path(self, channels_or_path: List[TypeMatrix], filtr: List[TypeMatrix], padding: bool = True) -> List[TypeMatrix]:
        pass

class __MatrixCreator__(ABC):
    @abstractmethod
    def create(self, height: int, width: int, value: int = -1) -> TypeMatrix:
        pass

    @abstractmethod
    def pad(self, matrix: TypeMatrix, pad_value: int = -1, pad_size: int = 1) -> TypeMatrix:
        pass

class __Pooling__:
    @staticmethod
    @abstractmethod
    def max_pool(matrix: TypeMatrix, pool_size: int, stride: int):
        pass

class __DataAugmentation__(ABC):
    @abstractmethod
    def augment(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

    @abstractmethod
    def horizontal_flip(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

    @abstractmethod
    def vertical_flip(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

    @abstractmethod
    def random_rotation(
        self,
        matrix_channels: MatrixChannels,
        angle_range: Tuple[int, int]
    ) -> MatrixChannels:
        pass

class __Thresholding__(ABC):
    @abstractmethod
    def apply_threshold(
        self,
        matrix: TypeMatrix,
        threshold: int
    ) -> TypeMatrix:
        pass

    @abstractmethod
    def adaptive_threshold(
        self,
        matrix: TypeMatrix,
        block_size: int,
        c: int
    ) -> TypeMatrix:
        pass

class __Normalization__(ABC):
    @abstractmethod
    def min_max_normalization(
        self,
        matrix_channels: MatrixChannels,
        new_min: float,
        new_max: float
    ) -> MatrixChannels:
        pass

    @abstractmethod
    def z_score_normalization(
        self,
        matrix_channels: MatrixChannels
    ) -> MatrixChannels:
        pass

class __FeatureExtraction__(ABC):
    @abstractmethod
    def extract_edges(self, matrix: TypeMatrix) -> TypeMatrix:
        pass

    @abstractmethod
    def sobel(self, matrix: TypeMatrix) -> TypeMatrix:
        pass

    @abstractmethod
    def prewitt(self, matrix: TypeMatrix) -> TypeMatrix:
        pass

    @abstractmethod
    def hog(self, matrix: TypeMatrix) -> List[float]:
        pass

    @abstractmethod
    def extract_features(self, matrix: TypeMatrix) -> List[float]:
        pass

class __DataExporter__(ABC):
    @abstractmethod
    def save_as_image(
        self,
        matrix: TypeIMG,
        path: str
    ) -> None:
        pass

    @abstractmethod
    def save_as_matrix(
        self,
        matrix_channels: MatrixChannels,
        path: str
    ) -> None:
        pass

class __ImageDataPreprocessing__(ABC):
    @abstractmethod
    def preprocess(self, path: str) -> MatrixChannels:
        pass

class __BatchProcessing__(ABC):
    @abstractmethod
    def create_batches(
        self,
        data: list[TypeMatrix],
        batch_size: int,
        shuffle: bool = True
    ) -> list[list[TypeMatrix]]:

        pass
    
    @abstractmethod
    def process_batch(
        self,
        paths: List[str]
    ) -> List[MatrixChannels]:
        pass

class __Dataset__(ABC):
    @abstractmethod
    def __len__(self) -> int:
        pass

    @abstractmethod
    def __getitem__(self, index: int):
        pass

class __CacheManager__(ABC):
    @abstractmethod
    def cache(self, data):
        pass

    @abstractmethod
    def load(self):
        pass

class __TransformPipeline__(ABC):
    @abstractmethod
    def apply(self, matrix_channels: MatrixChannels) -> MatrixChannels:
        pass

class ImageLoader(__ImageLoader__):
    def open_image(self, path):
        img = PILImage.open(path).convert("RGB")
        width, height = img.size
        return img, width, height

class ImageToMatrixConverter(__ImageToMatrixConverter__):
    def convert_image_to_matrix(self, path):
        img, width, height = self.open_image(path)
        matrix = []

        for y in range(height):
            row = []
            for x in range(width):
                row.append(img.getpixel((x, y)))
            matrix.append(row)

        return matrix

    def separate_channels(self, matrix):
        return [
            [[matrix[y][x][i] for x in range(len(matrix[0]))]
             for y in range(len(matrix))]
            for i in range(3)
        ]

class MatrixProcessor(__MatrixProcessor__):
    def normalization(self, matrix_channels):
        0

    def resize(self, matrix_channels):
        0

class GrayScaleProcessing(__GrayScaleProcessing__):
    @staticmethod
    def rgb_to_grayscale(matrix_channels):
        gray = []

        for row in matrix_channels:
            gray_row = []
            for (r, g, b) in row:
                value = int(0.299 * r + 0.587 * g + 0.114 * b)
                gray_row.append(value)
            gray.append(gray_row)

        return gray

    @staticmethod
    def grayscale_to_rgb(matrix):
        return [
            [(v, v, v) for v in row]
            for row in matrix
        ]

class ConvolutionActions(__ConvolutionActions__):
    @staticmethod
    def convolution_2d(matrix: TypeMatrix, filtrs: List[TypeMatrix] = None, dilated: int = 1) -> List[TypeMatrix]:
        if filtrs is None or len(filtrs) == 0:
            return [matrix]

        results = []
        h, w = len(matrix), len(matrix[0])

        for filtr in filtrs:
            fh, fw = len(filtr), len(filtr[0])
            result = []

            dil = dilated

            out_h = h - (fh - 1) * dil
            out_w = w - (fw - 1) * dil

            for y in range(out_h):
                row = []
                for x in range(out_w):
                    s = 0
                    for fy in range(fh):
                        for fx in range(fw):
                            s += matrix[y + fy * dil][x + fx * dil] * filtr[fy][fx]
                    row.append(s)
                result.append(row)
            results.append(result)

        return results

    @staticmethod
    def apply_filter_to_channels_or_path(channels_or_path: List[TypeMatrix], filtr: List[TypeMatrix], padding: bool = True) -> List[TypeMatrix]:
        results = []
        for channel in channels_or_path:
            if padding:
                channel = MatrixProcessor.pad(channel, -1, 1)
            results.append(
                ConvolutionActions.convolution_2d(channel, filtr)
            )

        return results

class MatrixCreator(__MatrixCreator__):
    def create(self, height, width, value):
        return [[value for _ in range(width)] for _ in range(height)]

    def pad(self, matrix, pad_value, pad_size):
        h, w = len(matrix), len(matrix[0])
        new_h, new_w = h + 2 * pad_size, w + 2 * pad_size
        new_matrix = self.create(new_h, new_w, pad_value)

        for y in range(h):
            for x in range(w):
                new_matrix[y + pad_size][x + pad_size] = matrix[y][x]

        return new_matrix

class Pooling(__Pooling__):
    @staticmethod
    def max_pool(matrix, pool_size=2, stride=1):
        def _max_window(M, x, y, pool_size):
            if pool_size == 2:
                return max(
                    M[y][x], M[y+1][x],
                    M[y][x+1], M[y+1][x+1]
                )
            return max(
                M[y + fy][x + fx]
                for fy in range(pool_size)
                for fx in range(pool_size)
            )
        
        return [
            [
                _max_window(matrix, x, y, pool_size)
                for x in range(0, len(matrix[0]) - pool_size + 1, stride)
            ]
            for y in range(0, len(matrix) - pool_size + 1, stride)
        ]
