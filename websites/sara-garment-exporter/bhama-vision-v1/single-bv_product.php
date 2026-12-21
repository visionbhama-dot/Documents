<?php
/**
 * Single product.
 *
 * @package Bhama_Vision
 */

get_header();

while ( have_posts() ) :
	the_post();

	$bv_terms   = get_the_terms( get_the_ID(), 'bv_product_cat' );
	$bv_term    = ( $bv_terms && ! is_wp_error( $bv_terms ) ) ? $bv_terms[0] : null;
	$bv_images  = array();
	if ( has_post_thumbnail() ) {
		$bv_images[] = get_post_thumbnail_id();
	}
	foreach ( array_filter( array_map( 'absint', explode( ',', bv_product_meta( 'gallery' ) ) ) ) as $bv_gid ) {
		if ( wp_attachment_is_image( $bv_gid ) && ! in_array( $bv_gid, $bv_images, true ) ) {
			$bv_images[] = $bv_gid;
		}
	}
	$bv_specs = array();
	foreach ( bv_product_fields() as $bv_key => $bv_field ) {
		if ( bv_product_meta( $bv_key ) ) {
			$bv_specs[ $bv_field[0] ] = bv_product_meta( $bv_key );
		}
	}
	/* translators: %s: product name. */
	$bv_wa = bv_whatsapp_url( sprintf( __( 'Hello, I am interested in "%1$s" (%2$s). Please share price and details.', 'bhama-vision' ), get_the_title(), get_permalink() ) );
	?>
	<div class="bv-product-top">
		<div class="bv-container"><?php bv_breadcrumbs(); ?></div>
	</div>

	<main id="primary" class="bv-main">
		<article <?php post_class( 'bv-product' ); ?>>
			<div class="bv-container bv-product__grid">
				<div class="bv-product__gallery">
					<div class="bv-product__main">
						<?php if ( $bv_images ) : ?>
							<a href="<?php echo esc_url( wp_get_attachment_image_url( $bv_images[0], 'full' ) ); ?>" data-lightbox="product" class="bv-product__main-link">
								<?php echo wp_get_attachment_image( $bv_images[0], 'large', false, array( 'class' => 'bv-product__main-img', 'fetchpriority' => 'high', 'alt' => get_the_title() ) ); ?>
								<span class="bv-gallery__zoom"><?php bv_the_icon( 'zoom', 24 ); ?></span>
							</a>
						<?php else : ?>
							<img class="bv-product__main-img" src="<?php echo esc_url( bv_demo_img( 'g-rack-neutral.jpg' ) ); ?>" alt="">
						<?php endif; ?>
					</div>
					<?php if ( count( $bv_images ) > 1 ) : ?>
						<div class="bv-product__thumbs">
							<?php foreach ( $bv_images as $bv_i => $bv_img ) : ?>
								<button type="button" class="bv-product__thumb<?php echo 0 === $bv_i ? ' is-active' : ''; ?>" data-large="<?php echo esc_url( wp_get_attachment_image_url( $bv_img, 'large' ) ); ?>" data-full="<?php echo esc_url( wp_get_attachment_image_url( $bv_img, 'full' ) ); ?>" aria-label="<?php echo esc_attr( sprintf( /* translators: %d: image number */ __( 'Show image %d', 'bhama-vision' ), $bv_i + 1 ) ); ?>">
									<?php echo wp_get_attachment_image( $bv_img, 'thumbnail', false, array( 'alt' => '' ) ); ?>
								</button>
							<?php endforeach; ?>
						</div>
						<div hidden>
							<?php foreach ( array_slice( $bv_images, 1 ) as $bv_img ) : ?>
								<a href="<?php echo esc_url( wp_get_attachment_image_url( $bv_img, 'full' ) ); ?>" data-lightbox="product"></a>
							<?php endforeach; ?>
						</div>
					<?php endif; ?>
				</div>

				<div class="bv-product__summary">
					<?php if ( $bv_term ) : ?>
						<a class="bv-eyebrow" href="<?php echo esc_url( get_term_link( $bv_term ) ); ?>"><?php echo esc_html( $bv_term->name ); ?></a>
					<?php endif; ?>
					<h1 class="bv-product__title"><?php the_title(); ?></h1>
					<?php if ( has_excerpt() ) : ?>
						<div class="bv-product__excerpt"><?php the_excerpt(); ?></div>
					<?php endif; ?>

					<?php if ( $bv_specs ) : ?>
						<table class="bv-specs">
							<tbody>
								<?php foreach ( $bv_specs as $bv_label => $bv_value ) : ?>
									<tr><th scope="row"><?php echo esc_html( $bv_label ); ?></th><td><?php echo esc_html( $bv_value ); ?></td></tr>
								<?php endforeach; ?>
							</tbody>
						</table>
					<?php endif; ?>

					<div class="bv-product__actions">
						<a class="bv-btn bv-btn--primary" href="#enquiry"><?php esc_html_e( 'Enquire Now', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
						<?php if ( $bv_wa ) : ?>
							<a class="bv-btn bv-btn--whatsapp" href="<?php echo esc_url( $bv_wa ); ?>" target="_blank" rel="noopener"><?php bv_the_icon( 'whatsapp', 18 ); ?> <?php esc_html_e( 'Ask on WhatsApp', 'bhama-vision' ); ?></a>
						<?php endif; ?>
					</div>

					<ul class="bv-product__assurance">
						<li><?php bv_the_icon( 'shield', 18 ); ?> <?php esc_html_e( 'Quality checked', 'bhama-vision' ); ?></li>
						<li><?php bv_the_icon( 'tag', 18 ); ?> <?php esc_html_e( 'Private label available', 'bhama-vision' ); ?></li>
						<li><?php bv_the_icon( 'globe', 18 ); ?> <?php esc_html_e( 'Worldwide shipping', 'bhama-vision' ); ?></li>
					</ul>
				</div>
			</div>

			<div class="bv-container bv-product__details">
				<div class="bv-product__content entry-content">
					<h2 class="bv-product__subtitle"><?php esc_html_e( 'Product Description', 'bhama-vision' ); ?></h2>
					<?php the_content(); ?>
				</div>
				<aside class="bv-product__enquiry" id="enquiry">
					<?php
					bv_enquiry_form(
						array(
							'title'   => __( 'Enquire About This Product', 'bhama-vision' ),
							'product' => get_the_title() . ( bv_product_meta( 'code' ) ? ' (' . bv_product_meta( 'code' ) . ')' : '' ),
							'compact' => true,
						)
					);
					?>
				</aside>
			</div>
		</article>

		<?php
		$bv_related = new WP_Query(
			array(
				'post_type'           => 'bv_product',
				'posts_per_page'      => 4,
				'post__not_in'        => array( get_the_ID() ),
				'no_found_rows'       => true,
				'ignore_sticky_posts' => true,
				'tax_query'           => $bv_term ? array( // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_tax_query
					array(
						'taxonomy' => 'bv_product_cat',
						'terms'    => $bv_term->term_id,
					),
				) : array(),
			)
		);
		if ( 0 === $bv_related->post_count ) {
			$bv_related = new WP_Query(
				array(
					'post_type'           => 'bv_product',
					'posts_per_page'      => 4,
					'post__not_in'        => array( get_the_ID() ),
					'no_found_rows'       => true,
					'ignore_sticky_posts' => true,
					'orderby'             => 'rand',
				)
			);
		}
		if ( $bv_related->have_posts() ) :
			?>
			<section class="bv-section bv-section--light bv-related">
				<div class="bv-container">
					<?php bv_section_heading( __( 'You may also like', 'bhama-vision' ), __( 'Related Products', 'bhama-vision' ) ); ?>
					<div class="bv-product-grid">
						<?php
						while ( $bv_related->have_posts() ) {
							$bv_related->the_post();
							get_template_part( 'template-parts/product-card' );
						}
						wp_reset_postdata();
						?>
					</div>
				</div>
			</section>
		<?php endif; ?>
	</main>
	<?php
endwhile;

get_footer();
