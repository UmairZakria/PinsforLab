import pandas as pd
import datetime

class ExcelExporter:
    def __init__(self, output_dir="."):
        self.output_dir = output_dir

    def format_pin_title(self, movie_title):
        return f"Watch & Download {movie_title} Full Movie (No Signup)"

    def format_description(self, movie):
        title = movie.get('item_title', '')
        cast = ", ".join(movie.get('arrayofcast', []))
        storyline = movie.get('storylineandcontext', '')
        url = movie.get('page_url', '')
        tags = movie.get('tags', [])
        
        # Clean title for hashtag (remove spaces and special chars)
        hashtag_title = "".join(e for e in title if e.isalnum())
        hashtags = f"#{hashtag_title} " + " ".join([f"#{tag.replace(' ', '')}" for tag in tags[:10]])

        description = (
            f"Watch {title} movie details and storyline overview 🎬\n\n"
            f"Cast: {cast}\n\n"
            f"Storyline:\n{storyline}\n\n"
            f"Explore complete movie insights, cast information, and streaming availability for {title}.\n\n"
            f"Visit now 👉 {url}\n\n"
            f"{hashtags}"
        )
        return description

    def export(self, movies, batch_num=None, board=None):
        """Export a list of movie dicts to an Excel file.

        Args:
            movies (list): List of movie dictionaries retrieved from TMDB.
            batch_num (optional): If provided, used to name the output file.
            board (str, optional): If provided, a "Board" column with this
                value will be added to every row. This allows tracking the
                Pinterest board name or similar metadata.
        """
        import os
        
        # Ensure output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        if batch_num is not None:
            filename = f"movies_pins_batch_{batch_num}.xlsx"
        else:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"movie_pins_{timestamp}.xlsx"
            
        filepath = os.path.join(self.output_dir, filename)

        data = []
        for movie in movies:
            row = {
                "Page URL": movie.get('page_url'),
                "Image URL": movie.get('image_url'),
                "Pin Title": self.format_pin_title(movie.get('item_title')),
                "Description": self.format_description(movie)
            }
            if board is not None:
                row["Board"] = board
            data.append(row)

        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)
        print(f"Exported {len(movies)} pins to {filepath}")
        return filepath
