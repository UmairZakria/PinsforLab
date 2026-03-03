from movie_fetcher import MovieFetcher
from duplicate_checker import DuplicateChecker
from excel_exporter import ExcelExporter
from batch_manager import BatchManager
import sys

def main():
    # Configuration
    target_count = 24
    
    # Mode selection: Set True for Discover (by Genre ID), False for Search (by text)
    is_discover_mode = True 
    
    Board = input("Enter Board Name (e.g. 'Romance Movies'): ").strip()

    # Common TMDB Genre IDs: 
    # 28=Action, 12=Adventure, 16=Animation, 35=Comedy, 80=Crime, 18=Drama, 
    # 10751=Family, 14=Fantasy, 27=Horror, 10749=Romance, 878=Sci-Fi, 
    # 53=Thriller, 10752=War, 37=Western
    
    # Note: For Discover mode, query MUST be a genre ID (e.g. "10749")
    # For Search mode, query can be any text (e.g. "Romance")
    search_queries = ["10749",] # Defaulting to Romance (ID 10749)
    year_range = "2020-2026"  # Optional: Set to None to remove year filter
    
    # Initialize components
    fetcher = MovieFetcher()
    checker = DuplicateChecker()
    batch_mgr = BatchManager()
    exporter = ExcelExporter(output_dir="pins")
    
    mode_str = "Discover" if is_discover_mode else "Search"
    print(f"Starting Movie Pin Generator ({mode_str} Mode) to get {target_count} unique pins ({year_range or 'All'}, with images)...")
    
    # Fetch data
    unique_movies = fetcher.get_unique_movies(
        search_queries, 
        target_count, 
        checker, 
        years=year_range, 
        has_image=True,
        issearch=not is_discover_mode,
        isdiscover=is_discover_mode
    )
    if len(unique_movies) < target_count:
        print(f"Warning: Only found {len(unique_movies)} unique movies. proceeding with available data.")
    
    if not unique_movies:
        print("No movies found. Exiting.")
        return

    # Get batch number
    batch_num = batch_mgr.get_next_batch_number()

    # Export to Excel (include board name as a column)
    filepath = exporter.export(unique_movies, batch_num=batch_num, board=Board)
    
    # Update local storage only after successful export
    for movie in unique_movies:
        checker.mark_as_processed(movie.get('item_title'))
    
    print(f"Done! Batch {batch_num} saved. local 'processed_titles.txt' has been updated.")

if __name__ == "__main__":
    main()
