<?php
/**
 * Home: testimonials (from the Testimonials post type).
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'testi_enable' ) ) {
	bv_section_placeholder( 'testimonials' );
	return;
}

$bv_query = new WP_Query(
	array(
		'post_type'      => 'bv_testimonial',
		'posts_per_page' => 9,
		'orderby'        => array( 'menu_order' => 'ASC', 'date' => 'DESC' ),
		'no_found_rows'  => true,
	)
);
if ( ! $bv_query->have_posts() ) {
	bv_section_placeholder( 'testimonials' );
	return;
}
?>
<section id="testimonials" class="bv-section bv-testimonials">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'testi_eyebrow' ), bv_opt( 'testi_title' ) ); ?>
		<div class="bv-testimonials__grid">
			<?php
			while ( $bv_query->have_posts() ) :
				$bv_query->the_post();
				$bv_rating = (int) get_post_meta( get_the_ID(), '_bv_rating', true );
				$bv_rating = $bv_rating ? $bv_rating : 5;
				$bv_role   = get_post_meta( get_the_ID(), '_bv_role', true );
				$bv_loc    = get_post_meta( get_the_ID(), '_bv_location', true );
				?>
				<figure class="bv-testimonial bv-reveal">
					<span class="bv-testimonial__quote"><?php bv_the_icon( 'quote', 34 ); ?></span>
					<div class="bv-stars" aria-label="<?php echo esc_attr( sprintf( /* translators: %d: rating */ __( '%d out of 5 stars', 'bhama-vision' ), $bv_rating ) ); ?>">
						<?php echo esc_html( str_repeat( '★', $bv_rating ) . str_repeat( '☆', 5 - $bv_rating ) ); ?>
					</div>
					<blockquote class="bv-testimonial__text"><?php echo wp_kses_post( wpautop( get_the_content() ) ); ?></blockquote>
					<figcaption class="bv-testimonial__author">
						<?php if ( has_post_thumbnail() ) : ?>
							<?php the_post_thumbnail( 'thumbnail', array( 'class' => 'bv-testimonial__avatar' ) ); ?>
						<?php else : ?>
							<span class="bv-testimonial__avatar bv-testimonial__avatar--initial"><?php echo esc_html( mb_substr( get_the_title(), 0, 1 ) ); ?></span>
						<?php endif; ?>
						<span>
							<strong><?php the_title(); ?></strong>
							<small><?php echo esc_html( implode( ' · ', array_filter( array( $bv_role, $bv_loc ) ) ) ); ?></small>
						</span>
					</figcaption>
				</figure>
			<?php endwhile; ?>
			<?php wp_reset_postdata(); ?>
		</div>
	</div>
</section>
