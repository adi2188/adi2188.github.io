# Aditya Kulkarni

GitHub Actions builds and publishes the site on pushes to main. Edit projects.json to add a project. Copy the Swara entry, change the name, description, note, HTTPS URL and unique lowercase slug, then commit. Each slug creates a project card and a redirect page.

Edit build.py for the homepage and templates, content/ for the archive, and assets/ for images, styles and the résumé. Run python3 build.py and python3 -m http.server 8000 --directory site to preview locally. Use a fresh build directory after removing projects.
