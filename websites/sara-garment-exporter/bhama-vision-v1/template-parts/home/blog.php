<?php
/**
 * Home: latest posts.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'blog_enable' ) ) {
	bv_section_placeholder( 'journal' );
	return;
}

$bv_query = new WP_Query(
	array(
		'post_type'           => 'post',
		'posts_per_page'      => 3,
		'ignore_sticky_posts' => true,
		'no_found_rows'       => true,
	)
);
if ( ! $bv_query->have_posts() ) {
	bv_section_placeholder( 'journal' );
	return;
}
$bv_blog_url = get_option( 'page_for_posts' ) ? get_permalink( get_option( 'page_for_posts' ) ) : '';
?>
<section id="journal" class="bv-section bv-section--light bv-journal">
	<div class="bv-container">
		<div class="bv-heading-row">
			<?php bv_section_heading( bv_opt( 'blog_eyebrow' ), bv_opt( 'blog_title' ), '', 'left' ); ?>
			<?php if ( $bv_blog_url ) : ?>
				<a class="bv-btn bv-btn--outline" href="<?php echo esc_url( $bv_blog_url ); ?>"><?php esc_html_e( 'All articles', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
			<?php endif; ?>
		</div>
		<div class="bv-post-grid">
			<?php
			while ( $bv_query->have_posts() ) {
				$bv_query->the_post();
				get_template_part( 'template-parts/content', 'card' );
			}
			wp_reset_postdata();
			?>
		</div>
	</div>
</section>
