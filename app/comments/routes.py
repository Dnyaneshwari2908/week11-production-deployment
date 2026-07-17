from flask import redirect, url_for, flash
from flask_login import login_required, current_user

from . import comments
from .forms import CommentForm

from app import db
from app.models import Comment, Post


@comments.route("/add/<int:post_id>", methods=["POST"])
@login_required
def add_comment(post_id):

    form = CommentForm()

    post = Post.query.get_or_404(post_id)

    if form.validate_on_submit():

        comment = Comment(
    text=form.content.data,
    user=current_user,
    post=post
)

        db.session.add(comment)
        db.session.commit()

        flash("Comment Added Successfully!")

    return redirect(url_for("posts.view_post", post_id=post.id))