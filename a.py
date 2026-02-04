from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Store blogs in memory
blogs = []

@app.route("/")
def index():
    # Show all blogs
    return render_template("h.html", blogs=blogs)

@app.route("/new", methods=["GET", "POST"])
def new_blog():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        blog = {"title": title, "content": content}
        blogs.append(blog)
        return redirect("/")  # Go back to homepage
    return render_template("m.html")

if __name__ == "__main__":
    app.run(debug=True)
