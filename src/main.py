import argparse
import os

import numpy as np

from compression import (
    compress_matrix,
    compress_image
)


def process_matrix_file(file_path, k_values):

    A = np.loadtxt(file_path)

    file_name = os.path.splitext(
        os.path.basename(file_path)
    )[0]

    output_dir = os.path.join(
        "matrix_results",
        file_name
    )

    os.makedirs(output_dir, exist_ok=True)

    compress_matrix(
        A=A,
        k_values=k_values,
        output_dir=output_dir
    )


def process_image_file(file_path, k_values):

    file_name = os.path.splitext(
        os.path.basename(file_path)
    )[0]

    output_dir = os.path.join(
        "image_results",
        file_name
    )

    os.makedirs(output_dir, exist_ok=True)

    compress_image(
        image_path=file_path,
        k_values=k_values,
        output_dir=output_dir
    )


def main():

    parser = argparse.ArgumentParser(
        description="QR Compression using Householder"
    )

    # =====================================================
    # INPUT TYPE
    # =====================================================

    parser.add_argument(
        "-i",
        "--input-type",
        required=True,
        choices=["matrix", "image"],
        help="Input type: matrix or image"
    )

    # =====================================================
    # FILE PATH
    # =====================================================

    parser.add_argument(
        "-f",
        "--file",
        required=False,
        help="Path to input file"
    )

    # =====================================================
    # K VALUES
    # =====================================================

    parser.add_argument(
        "-k",
        "--k-values",
        nargs="+",
        type=int,
        required=True,
        help="List of k values"
    )

    args = parser.parse_args()

    # =====================================================
    # MATRIX MODE
    # =====================================================

    if args.input_type == "matrix":

        # -------------------------------------------------
        # SINGLE FILE
        # -------------------------------------------------

        if args.file:

            process_matrix_file(
                args.file,
                args.k_values
            )

        # -------------------------------------------------
        # ALL FILES IN matrix/
        # -------------------------------------------------

        else:

            matrix_dir = "matrix"

            for file_name in os.listdir(matrix_dir):

                if file_name.endswith(".txt"):

                    file_path = os.path.join(
                        matrix_dir,
                        file_name
                    )

                    print("=" * 60)
                    print(f"Processing: {file_path}")

                    process_matrix_file(
                        file_path,
                        args.k_values
                    )

    # =====================================================
    # IMAGE MODE
    # =====================================================

    elif args.input_type == "image":

        # -------------------------------------------------
        # SINGLE FILE
        # -------------------------------------------------

        if args.file:

            process_image_file(
                args.file,
                args.k_values
            )

        # -------------------------------------------------
        # ALL FILES IN image/
        # -------------------------------------------------

        else:

            image_dir = "image"

            for file_name in os.listdir(image_dir):

                if file_name.lower().endswith(
                        (".png", ".jpg", ".jpeg", ".bmp")
                ):

                    file_path = os.path.join(
                        image_dir,
                        file_name
                    )

                    print("=" * 60)
                    print(f"Processing: {file_path}")

                    process_image_file(
                        file_path,
                        args.k_values
                    )


if __name__ == "__main__":

    main()