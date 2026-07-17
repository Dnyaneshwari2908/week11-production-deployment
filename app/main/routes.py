from flask import render_template
from . import main
from app.models import Post
from app.comments.forms import CommentForm


@main.route("/")
def home():

    posts = Post.query.order_by(Post.id.desc()).all()

    form = CommentForm()

    return render_template(
        "main/home.html",
        posts=posts,
        form=form
    )