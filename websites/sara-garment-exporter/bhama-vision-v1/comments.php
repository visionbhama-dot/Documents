<?php
/**
 * Comments.
 *
 * @package Bhama_Vision
 */

if ( post_password_required() ) {
	return;
}
?>
<section id="comments" class="bv-comments">
	<?php if ( have_comments() ) : ?>
		<h2 class="bv-comments__title">
			<?php
			/* translators: %d: number of comments. */
			echo esc_html( sprintf( _n( '%d Comment', '%d Comments', get_comments_number(), 'bhama-vision' ), get_comments_number() ) );
			?>
		</h2>
		<ol class="comment-list">
			<?php
			wp_list_comments(
				array(
					'style'       => 'ol',
					'short_ping'  => true,
					'avatar_size' => 48,
				)
			);
			?>
		</ol>
		<?php the_comments_navigation(); ?>
	<?php endif; ?>

	<?php if ( ! comments_open() && get_comments_number() ) : ?>
		<p class="no-comments"><?php esc_html_e( 'Comments are closed.', 'bhama-vision' ); ?></p>
	<?php endif; ?>

	<?php
	comment_form(
		array(
			'class_submit' => 'bv-btn bv-btn--primary',
		)
	);
	?>
</section>
