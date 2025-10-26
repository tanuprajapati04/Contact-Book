from PIL import Image, ImageDraw, ImageOps
import os

class ImageProcessor:
    @staticmethod
    def create_circular_image(image_path, output_size=(100, 100)):
        """Create a circular version of the image"""
        try:
            # Open and resize image
            image = Image.open(image_path)
            image = image.resize(output_size, Image.Resampling.LANCZOS)
            
            # Create circular mask
            mask = Image.new('L', output_size, 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.ellipse((0, 0) + output_size, fill=255)
            
            # Apply circular mask
            output = Image.new('RGBA', output_size, (0, 0, 0, 0))
            output.paste(image, (0, 0), mask)
            
            return output
            
        except Exception as e:
            print(f"Error processing image: {e}")
            return None
            
    @staticmethod
    def compress_image(image_path, max_size=(800, 800), quality=85):
        """Compress image for storage"""
        try:
            image = Image.open(image_path)
            image.thumbnail(max_size, Image.Resampling.LANCZOS)
            
            # Convert to RGB if necessary
            if image.mode in ('RGBA', 'P'):
                image = image.convert('RGB')
                
            # Save compressed version
            compressed_path = image_path.replace('.', '_compressed.')
            image.save(compressed_path, 'JPEG', quality=quality, optimize=True)
            
            return compressed_path
            
        except Exception as e:
            print(f"Error compressing image: {e}")
            return image_path