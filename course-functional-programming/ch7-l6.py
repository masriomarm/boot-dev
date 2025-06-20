def new_resizer(max_width, max_height):
    def set_min(min_width=0, min_height=0):
        if min_width > max_width or min_height > max_height:
            raise Exception("minimum size cannot exceed maximum size")

        def set_dims(width, height):
            h = height
            if h < min_height:
                h = min_height
            if h > max_height:
                h = max_height

            w = width
            if w < min_width:
                w = min_width
            if w > max_width:
                w = max_width

            return w, h
        return set_dims
    return set_min


def main():
    # Step 1: Create the resizer with maximum dimensions
    set_min_size = new_resizer(800, 600)

    # Step 2: Set the minimum dimensions
    resize_image = set_min_size(200, 100)

    # Step 3: Resize the image
    new_width, new_height = resize_image(1000, 500)

    # Step 4: Output the result
    print(new_width, new_height)  # Output: 800, 500

    # With currying syntax
    print(new_resizer(800, 600)(200, 100)(1000, 500))  # Output: (800, 500)


main()
