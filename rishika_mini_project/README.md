# 🍬 Rishika's Portfolio Website

A beautiful portfolio website with a sweets and candies waffles techy theme, featuring a full-stack implementation with Flask backend and SQLite database.

## 🎨 Features

- **Sweets & Candies Theme**: Beautiful pastel colors with candy and waffle-inspired design elements
- **Responsive Design**: Works perfectly on all devices
- **Database Integration**: Stores contact form submissions in SQLite database
- **Visitor Counter**: Tracks and displays website visitors
- **Certificate Gallery**: Showcase your certifications with a popup viewer
- **Admin Panel**: View all contact messages at `/admin`
- **Smooth Animations**: Scroll reveal effects and interactive elements

## 📁 Project Structure

```
rishika_mini_project/
│
├── index.html          # Main HTML file
├── style.css           # Styles with candy theme
├── script.js           # JavaScript for interactions
├── server.py           # Flask backend server
├── database.py         # Database operations
├── portfolio.db        # SQLite database (created automatically)
├── README.md           # This file
│
└── images/             # Create this folder and add your images
    ├── pfp.jpeg        # Your profile photo
    └── [certificates]  # Your certificate images
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Install Required Packages**

Open PowerShell in the project folder and run:

```powershell
pip install flask flask-cors
```

2. **Create Images Folder**

Create a folder named `images` in the project directory and add:
- Your profile photo as `pfp.jpeg`
- Your certificate images (update filenames in HTML if needed)

### Running the Website

1. **Start the Server**

```powershell
python server.py
```

2. **Access the Website**

Open your browser and go to:
- **Main Website**: http://localhost:5000
- **Admin Panel**: http://localhost:5000/admin

## Deploying to Render

This project is now configured for Render with:

- `requirements.txt` for Python dependencies
- `render.yaml` for one-click service setup
- `DATABASE_PATH=/var/data/portfolio.db` so SQLite can live on a persistent Render disk

### Steps

1. Push this project to GitHub.
2. Sign in to Render and choose **New +** -> **Blueprint**.
3. Select your GitHub repository.
4. Render will detect `render.yaml` and create:
   - a Python web service
   - a persistent disk mounted at `/var/data`
5. Deploy the service.

After deployment, your site will be available on your Render URL, and the admin page will be at:

- `https://your-service-name.onrender.com/admin`

### Important Note About the Database

The contact messages use SQLite. On Render, SQLite data is only retained if the database file is stored on a persistent disk. This repo is configured for that through the `DATABASE_PATH` environment variable in `render.yaml`.

Because Render persistent disks require a paid web service, the blueprint uses the `starter` plan. If you switch this service to the free plan, the filesystem becomes ephemeral and saved contact messages can disappear after redeploys or restarts.

### Stopping the Server

Press `Ctrl + C` in the PowerShell window where the server is running.

## 🎯 Usage

### Contact Form

Users can send messages through the contact form. All messages are stored in the database and can be viewed in the admin panel.

### Admin Panel

Visit `http://localhost:5000/admin` to view all contact form submissions in a table format.

### Visitor Counter

The website automatically tracks visitors. The count is displayed on the homepage.

## 🎨 Customization

### Colors

Edit the CSS variables in `style.css`:

```css
:root {
    --candy-pink: #ff6b9d;
    --candy-purple: #c56cf0;
    --candy-blue: #4facfe;
    --candy-mint: #7bed9f;
    --candy-orange: #ffa502;
    /* ... more colors */
}
```

### Content

Edit the text content directly in `index.html`:
- Update the "About Me" section
- Modify skills
- Change social media links in the footer

## 🐛 Troubleshooting

**Problem**: Server won't start
- **Solution**: Make sure Flask is installed: `pip install flask flask-cors`

**Problem**: Images not showing
- **Solution**: Ensure the `images` folder exists and contains your images

**Problem**: Contact form not working
- **Solution**: Check that the server is running at `http://localhost:5000`

**Problem**: "Module not found" error
- **Solution**: Install missing packages: `pip install flask flask-cors`

## 📝 Database

The website uses SQLite database with two tables:

1. **contacts**: Stores contact form submissions
2. **visitor_stats**: Tracks visitor count

The database file (`portfolio.db`) is created automatically when you first run the server.

## 🌟 Tips

- Use VS Code to edit the files
- Test the website in different browsers
- Update your social media links in the footer
- Add more certificates by uploading images to the `images` folder

## 📧 Support

If you encounter any issues, make sure:
1. Python is installed correctly
2. All required packages are installed
3. The server is running before accessing the website
4. Your images are in the correct folder

---

Made with 🍬 and ❤️ by Rishika
