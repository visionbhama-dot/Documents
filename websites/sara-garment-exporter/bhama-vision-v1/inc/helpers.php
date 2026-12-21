<?php
/**
 * Helper functions and default theme options.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * URL of a bundled demo image.
 *
 * @param string $file File name inside assets/images/demo.
 * @return string
 */
function bv_demo_img( $file ) {
	return BV_URI . '/assets/images/demo/' . $file;
}

/**
 * Default values for every Customizer option.
 *
 * @return array
 */
function bv_defaults() {
	static $defaults = null;
	if ( null !== $defaults ) {
		return $defaults;
	}

	$defaults = array(
		// Brand.
		'color_primary'      => '#7a1f2b',
		'color_accent'       => '#c39a4a',
		'color_dark'         => '#1c1714',
		'color_light'        => '#faf6ef',
		'logo_text'          => "SaRa's",
		'logo_subtext'       => 'Garment Exporter',
		'show_topbar'        => true,
		'header_cta_label'   => __( 'Get a Quote', 'bhama-vision' ),
		'header_cta_url'     => '#enquiry',
		'show_whatsapp_btn'  => true,

		// Contact.
		'business_name'      => "SaRa's Garment Exporter",
		'address'            => 'Shop No 280, Vardhman Plus Citi Mall, Dwarka Phase 1, Sector 23, Dwarka, New Delhi, Delhi 110077',
		'phone'              => '098109 80269',
		'phone_2'            => '',
		'whatsapp'           => '919810980269',
		'whatsapp_message'   => __( "Hello SaRa's Garment Exporter, I would like to know more about your products.", 'bhama-vision' ),
		'email'              => '',
		'hours'              => '',
		'map_query'          => 'Vardhman Plus Citi Mall, Sector 23, Dwarka, New Delhi 110077',
		'enquiry_email'      => '',
		'social_facebook'    => '',
		'social_instagram'   => '',
		'social_linkedin'    => '',
		'social_youtube'     => '',
		'social_x'           => '',

		// Hero.
		'hero_enable'        => true,
		'hero_autoplay'      => true,
		'hero_1_image'       => bv_demo_img( 'hero-heritage-saree.jpg' ),
		'hero_1_eyebrow'     => __( 'Made in India · Shipped Worldwide', 'bhama-vision' ),
		'hero_1_title'       => __( 'Timeless Indian Craft, Tailored for Global Wardrobes', 'bhama-vision' ),
		'hero_1_text'        => __( 'Silk sarees, ethnic sets and contemporary apparel, made with care and exported to buyers, boutiques and brands around the world.', 'bhama-vision' ),
		'hero_1_btn1_label'  => __( 'Explore Collections', 'bhama-vision' ),
		'hero_1_btn1_url'    => '/products/',
		'hero_1_btn2_label'  => __( 'Request a Quote', 'bhama-vision' ),
		'hero_1_btn2_url'    => '#enquiry',
		'hero_2_image'       => bv_demo_img( 'hero-export-port.jpg' ),
		'hero_2_eyebrow'     => __( 'Export House · New Delhi', 'bhama-vision' ),
		'hero_2_title'       => __( 'Reliable Bulk Supply, From Sampling to Shipment', 'bhama-vision' ),
		'hero_2_text'        => __( 'Private label, custom sizing and export-ready packing, with clear timelines and quality checks at every stage.', 'bhama-vision' ),
		'hero_2_btn1_label'  => __( 'Our Export Process', 'bhama-vision' ),
		'hero_2_btn1_url'    => '#process',
		'hero_2_btn2_label'  => __( 'Talk to Us', 'bhama-vision' ),
		'hero_2_btn2_url'    => '#enquiry',
		'hero_3_image'       => bv_demo_img( 'runway.jpg' ),
		'hero_3_eyebrow'     => __( 'New Season Collections', 'bhama-vision' ),
		'hero_3_title'       => __( 'Fashion-Forward Designs, Consistent Quality', 'bhama-vision' ),
		'hero_3_text'        => __( 'From festive ethnic wear to everyday western styles, built to your brief and your market.', 'bhama-vision' ),
		'hero_3_btn1_label'  => __( 'View Products', 'bhama-vision' ),
		'hero_3_btn1_url'    => '/products/',
		'hero_3_btn2_label'  => '',
		'hero_3_btn2_url'    => '',

		// Highlights strip.
		'hl_enable'          => true,
		'hl_1_icon'          => 'globe',
		'hl_1_title'         => __( 'Worldwide Export', 'bhama-vision' ),
		'hl_1_text'          => __( 'Air & sea freight with export documentation', 'bhama-vision' ),
		'hl_2_icon'          => 'needle',
		'hl_2_title'         => __( 'Custom Manufacturing', 'bhama-vision' ),
		'hl_2_text'          => __( 'Private label, sizing and fabric choices', 'bhama-vision' ),
		'hl_3_icon'          => 'shield',
		'hl_3_title'         => __( 'Quality Checked', 'bhama-vision' ),
		'hl_3_text'          => __( 'Inspection before every dispatch', 'bhama-vision' ),
		'hl_4_icon'          => 'box',
		'hl_4_title'         => __( 'Flexible MOQ', 'bhama-vision' ),
		'hl_4_text'          => __( 'Bulk orders and boutique quantities', 'bhama-vision' ),

		// About.
		'about_enable'       => true,
		'about_image_1'      => bv_demo_img( 'about-saree.jpg' ),
		'about_image_2'      => bv_demo_img( 'about-tailor.jpg' ),
		'about_eyebrow'      => __( 'About Us', 'bhama-vision' ),
		'about_title'        => __( "Delhi's Trusted Partner for Indian & Contemporary Garments", 'bhama-vision' ),
		'about_text'         => __( "SaRa's Garment Exporter supplies quality garments from New Delhi to retailers, wholesalers and fashion labels. We combine traditional Indian textiles and handwork with modern production, so every order arrives the way you planned it.", 'bhama-vision' ),
		'about_points'       => __( "Silk sarees, ethnic wear and western apparel\nPrivate label and custom design development\nCareful quality checks and export packing\nTransparent pricing and on-time delivery", 'bhama-vision' ),
		'about_badge_number' => '100%',
		'about_badge_label'  => __( 'Quality Assured', 'bhama-vision' ),
		'about_btn_label'    => __( 'More About Us', 'bhama-vision' ),
		'about_btn_url'      => '/about-us/',

		// Collections.
		'cats_enable'        => true,
		'cats_eyebrow'       => __( 'Our Collections', 'bhama-vision' ),
		'cats_title'         => __( 'Crafted Across Categories', 'bhama-vision' ),
		'cats_text'          => __( 'Browse our core product lines. Every style can be customised in fabric, colour, size range and branding.', 'bhama-vision' ),
		'cats_count'         => 6,

		// Featured products.
		'prod_enable'        => true,
		'prod_eyebrow'       => __( 'Featured Products', 'bhama-vision' ),
		'prod_title'         => __( 'Signature Styles Buyers Love', 'bhama-vision' ),
		'prod_text'          => __( 'A selection from our current range. Ask for the full catalogue and price list.', 'bhama-vision' ),
		'prod_count'         => 8,
		'prod_source'        => 'featured',

		// Stats.
		'stats_enable'       => true,
		'stats_image'        => bv_demo_img( 'export-containers.jpg' ),
		'stat_1_number'      => '10',
		'stat_1_suffix'      => '+',
		'stat_1_label'       => __( 'Years of Experience', 'bhama-vision' ),
		'stat_2_number'      => '500',
		'stat_2_suffix'      => '+',
		'stat_2_label'       => __( 'Designs Every Season', 'bhama-vision' ),
		'stat_3_number'      => '20',
		'stat_3_suffix'      => '+',
		'stat_3_label'       => __( 'Countries Served', 'bhama-vision' ),
		'stat_4_number'      => '1000',
		'stat_4_suffix'      => '+',
		'stat_4_label'       => __( 'Happy Buyers', 'bhama-vision' ),

		// Why choose us.
		'why_enable'         => true,
		'why_eyebrow'        => __( 'Why Choose Us', 'bhama-vision' ),
		'why_title'          => __( 'Built Around What Buyers Need', 'bhama-vision' ),
		'why_text'           => __( 'We keep sourcing, production and shipping simple, so you can focus on selling.', 'bhama-vision' ),
		'why_1_icon'         => 'leaf',
		'why_1_title'        => __( 'Premium Fabrics', 'bhama-vision' ),
		'why_1_text'         => __( 'Pure silks, cottons, rayons and blends sourced from trusted mills and weavers.', 'bhama-vision' ),
		'why_2_icon'         => 'needle',
		'why_2_title'        => __( 'Skilled Craftsmanship', 'bhama-vision' ),
		'why_2_text'         => __( 'Experienced tailors and artisans for embroidery, zari, prints and fine finishing.', 'bhama-vision' ),
		'why_3_icon'         => 'tag',
		'why_3_title'        => __( 'Private Label', 'bhama-vision' ),
		'why_3_text'         => __( 'Your labels, tags and packaging, developed to match your brand.', 'bhama-vision' ),
		'why_4_icon'         => 'shield',
		'why_4_title'        => __( 'Strict Quality Control', 'bhama-vision' ),
		'why_4_text'         => __( 'Measurement, stitching and finishing checks before every shipment.', 'bhama-vision' ),
		'why_5_icon'         => 'ship',
		'why_5_title'        => __( 'Export Ready', 'bhama-vision' ),
		'why_5_text'         => __( 'Export packing, documentation and freight coordination handled for you.', 'bhama-vision' ),
		'why_6_icon'         => 'chat',
		'why_6_title'        => __( 'Responsive Support', 'bhama-vision' ),
		'why_6_text'         => __( 'Quick replies on call, email and WhatsApp, with regular order updates.', 'bhama-vision' ),

		// Process.
		'process_enable'     => true,
		'process_eyebrow'    => __( 'How We Work', 'bhama-vision' ),
		'process_title'      => __( 'From Enquiry to Delivery in Four Steps', 'bhama-vision' ),
		'process_1_title'    => __( 'Share Your Brief', 'bhama-vision' ),
		'process_1_text'     => __( 'Tell us the styles, fabrics, quantities and target price you have in mind.', 'bhama-vision' ),
		'process_2_title'    => __( 'Sampling & Approval', 'bhama-vision' ),
		'process_2_text'     => __( 'We develop samples and refine them with you until they are right.', 'bhama-vision' ),
		'process_3_title'    => __( 'Production & QC', 'bhama-vision' ),
		'process_3_text'     => __( 'Bulk production with in-line and final quality inspections.', 'bhama-vision' ),
		'process_4_title'    => __( 'Packing & Shipping', 'bhama-vision' ),
		'process_4_text'     => __( 'Export packing, documents and dispatch by air or sea to your door.', 'bhama-vision' ),

		// Gallery.
		'gallery_enable'     => true,
		'gallery_eyebrow'    => __( 'Gallery', 'bhama-vision' ),
		'gallery_title'      => __( 'Inside Our World', 'bhama-vision' ),
		'gallery_1'          => bv_demo_img( 'g-rack-earth.jpg' ),
		'gallery_2'          => bv_demo_img( 'p-pink-silk-saree.jpg' ),
		'gallery_3'          => bv_demo_img( 'g-shirts-pastel.jpg' ),
		'gallery_4'          => bv_demo_img( 'g-boutique.jpg' ),
		'gallery_5'          => bv_demo_img( 'p-green-kurti-set.jpg' ),
		'gallery_6'          => bv_demo_img( 'g-hangers-floral.jpg' ),

		// Testimonials.
		'testi_enable'       => true,
		'testi_eyebrow'      => __( 'Testimonials', 'bhama-vision' ),
		'testi_title'        => __( 'What Our Buyers Say', 'bhama-vision' ),

		// CTA.
		'cta_enable'         => true,
		'cta_image'          => bv_demo_img( 'showroom.jpg' ),
		'cta_title'          => __( 'Looking for a Dependable Garment Supplier?', 'bhama-vision' ),
		'cta_text'           => __( 'Send us your requirements and get a tailored quotation within 24 hours.', 'bhama-vision' ),
		'cta_btn_label'      => __( 'Get Your Quote', 'bhama-vision' ),
		'cta_btn_url'        => '#enquiry',

		// Blog.
		'blog_enable'        => true,
		'blog_eyebrow'       => __( 'Insights', 'bhama-vision' ),
		'blog_title'         => __( 'Latest From Our Journal', 'bhama-vision' ),

		// Contact section.
		'contact_enable'     => true,
		'contact_eyebrow'    => __( 'Get in Touch', 'bhama-vision' ),
		'contact_title'      => __( 'Visit Our Showroom or Send an Enquiry', 'bhama-vision' ),
		'contact_text'       => __( 'Share your requirement and our team will get back to you with designs, pricing and timelines.', 'bhama-vision' ),
		'show_map'           => true,

		// Footer.
		'footer_about'       => __( 'Manufacturer and exporter of silk sarees, ethnic wear and contemporary garments from New Delhi, India.', 'bhama-vision' ),
		'footer_copyright'   => "© {year} SaRa's Garment Exporter. All rights reserved.",
		'footer_credit'      => 'Designed by Bhama Vision',
	);

	return $defaults;
}

/**
 * Read a theme option with its default.
 *
 * @param string $key Option key.
 * @return mixed
 */
function bv_opt( $key ) {
	$defaults = bv_defaults();
	$default  = isset( $defaults[ $key ] ) ? $defaults[ $key ] : '';
	return get_theme_mod( $key, $default );
}

/**
 * Resolve a URL option. Relative paths (starting with "/") are made absolute
 * against the site URL, and "#anchor" links point to the homepage section when
 * used outside the front page (except #enquiry, which every page provides).
 *
 * @param string $url Raw URL.
 * @return string
 */
function bv_url( $url ) {
	$url = trim( (string) $url );
	if ( '' === $url ) {
		return '';
	}
	if ( 0 === strpos( $url, '#' ) ) {
		if ( '#enquiry' === $url || is_front_page() ) {
			return $url;
		}
		return home_url( '/' ) . $url;
	}
	if ( 0 === strpos( $url, '/' ) && 0 !== strpos( $url, '//' ) ) {
		return home_url( $url );
	}
	return $url;
}

/**
 * Phone number in tel: format, assuming India (+91) for 10/11-digit local numbers.
 *
 * @param string $phone Display phone.
 * @return string
 */
function bv_tel( $phone ) {
	$digits = preg_replace( '/[^0-9+]/', '', (string) $phone );
	if ( '' === $digits ) {
		return '';
	}
	if ( '+' !== $digits[0] ) {
		$digits = ltrim( $digits, '0' );
		if ( 10 === strlen( $digits ) ) {
			$digits = '+91' . $digits;
		} else {
			$digits = '+' . $digits;
		}
	}
	return 'tel:' . $digits;
}

/**
 * WhatsApp click-to-chat link.
 *
 * @param string $message Optional prefilled message.
 * @return string Empty when no number is configured.
 */
function bv_whatsapp_url( $message = '' ) {
	$number = preg_replace( '/[^0-9]/', '', (string) bv_opt( 'whatsapp' ) );
	if ( '' === $number ) {
		return '';
	}
	if ( '' === $message ) {
		$message = bv_opt( 'whatsapp_message' );
	}
	return 'https://wa.me/' . $number . ( $message ? '?text=' . rawurlencode( $message ) : '' );
}

/**
 * Social links that have a URL set.
 *
 * @return array network => url
 */
function bv_social_links() {
	$out = array();
	foreach ( array( 'facebook', 'instagram', 'linkedin', 'youtube', 'x' ) as $network ) {
		$url = bv_opt( 'social_' . $network );
		if ( $url ) {
			$out[ $network ] = $url;
		}
	}
	return $out;
}

/**
 * Print a section heading block.
 *
 * @param string $eyebrow Small label above the title.
 * @param string $title   Title.
 * @param string $text    Optional intro.
 * @param string $align   center|left.
 */
function bv_section_heading( $eyebrow, $title, $text = '', $align = 'center' ) {
	if ( ! $eyebrow && ! $title && ! $text ) {
		return;
	}
	echo '<div class="bv-heading bv-heading--' . esc_attr( $align ) . ' bv-reveal">';
	if ( $eyebrow ) {
		echo '<span class="bv-eyebrow">' . esc_html( $eyebrow ) . '</span>';
	}
	if ( $title ) {
		echo '<h2 class="bv-heading__title">' . esc_html( $title ) . '</h2>';
	}
	if ( $text ) {
		echo '<p class="bv-heading__text">' . esc_html( $text ) . '</p>';
	}
	echo '</div>';
}

/**
 * Inner-page banner with title and breadcrumbs.
 *
 * @param string $title    Title.
 * @param string $subtitle Optional subtitle.
 * @param string $image    Optional background image URL.
 */
function bv_page_header( $title, $subtitle = '', $image = '' ) {
	if ( ! $image ) {
		$image = get_header_image() ? get_header_image() : bv_demo_img( 'g-rack-earth.jpg' );
	}
	?>
	<section class="bv-page-header" style="background-image:url('<?php echo esc_url( $image ); ?>')">
		<div class="bv-container">
			<?php bv_breadcrumbs(); ?>
			<h1 class="bv-page-header__title"><?php echo wp_kses_post( $title ); ?></h1>
			<?php if ( $subtitle ) : ?>
				<p class="bv-page-header__subtitle"><?php echo wp_kses_post( $subtitle ); ?></p>
			<?php endif; ?>
		</div>
	</section>
	<?php
}

/**
 * Simple breadcrumbs.
 */
function bv_breadcrumbs() {
	if ( is_front_page() ) {
		return;
	}
	$items   = array();
	$items[] = '<a href="' . esc_url( home_url( '/' ) ) . '">' . esc_html__( 'Home', 'bhama-vision' ) . '</a>';

	if ( is_singular( 'bv_product' ) ) {
		$items[] = '<a href="' . esc_url( get_post_type_archive_link( 'bv_product' ) ) . '">' . esc_html__( 'Products', 'bhama-vision' ) . '</a>';
		$terms   = get_the_terms( get_the_ID(), 'bv_product_cat' );
		if ( $terms && ! is_wp_error( $terms ) ) {
			$items[] = '<a href="' . esc_url( get_term_link( $terms[0] ) ) . '">' . esc_html( $terms[0]->name ) . '</a>';
		}
		$items[] = '<span>' . esc_html( get_the_title() ) . '</span>';
	} elseif ( is_tax( 'bv_product_cat' ) ) {
		$items[] = '<a href="' . esc_url( get_post_type_archive_link( 'bv_product' ) ) . '">' . esc_html__( 'Products', 'bhama-vision' ) . '</a>';
		$items[] = '<span>' . esc_html( single_term_title( '', false ) ) . '</span>';
	} elseif ( is_post_type_archive( 'bv_product' ) ) {
		$items[] = '<span>' . esc_html__( 'Products', 'bhama-vision' ) . '</span>';
	} elseif ( is_singular( 'post' ) ) {
		$blog = get_option( 'page_for_posts' );
		if ( $blog ) {
			$items[] = '<a href="' . esc_url( get_permalink( $blog ) ) . '">' . esc_html( get_the_title( $blog ) ) . '</a>';
		}
		$items[] = '<span>' . esc_html( get_the_title() ) . '</span>';
	} elseif ( is_page() ) {
		foreach ( array_reverse( get_post_ancestors( get_the_ID() ) ) as $ancestor ) {
			$items[] = '<a href="' . esc_url( get_permalink( $ancestor ) ) . '">' . esc_html( get_the_title( $ancestor ) ) . '</a>';
		}
		$items[] = '<span>' . esc_html( get_the_title() ) . '</span>';
	} elseif ( is_search() ) {
		$items[] = '<span>' . esc_html__( 'Search', 'bhama-vision' ) . '</span>';
	} elseif ( is_404() ) {
		$items[] = '<span>' . esc_html__( 'Page not found', 'bhama-vision' ) . '</span>';
	} elseif ( is_home() ) {
		$items[] = '<span>' . esc_html( get_the_title( get_option( 'page_for_posts' ) ) ? get_the_title( get_option( 'page_for_posts' ) ) : __( 'Blog', 'bhama-vision' ) ) . '</span>';
	} elseif ( is_archive() ) {
		$items[] = '<span>' . wp_strip_all_tags( get_the_archive_title() ) . '</span>';
	}

	echo '<nav class="bv-breadcrumbs" aria-label="' . esc_attr__( 'Breadcrumb', 'bhama-vision' ) . '">' . implode( '<span class="sep">/</span>', $items ) . '</nav>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped -- items escaped above.
}

/**
 * Product meta value.
 *
 * @param string   $key     Meta key without prefix.
 * @param int|null $post_id Post ID.
 * @return string
 */
function bv_product_meta( $key, $post_id = null ) {
	$post_id = $post_id ? $post_id : get_the_ID();
	return (string) get_post_meta( $post_id, '_bv_' . $key, true );
}

/**
 * Image URL for a product collection term (falls back to newest product image).
 *
 * @param WP_Term $term Term.
 * @param string  $size Image size.
 * @return string
 */
function bv_term_image( $term, $size = 'bv-card' ) {
	$id = (int) get_term_meta( $term->term_id, '_bv_image', true );
	if ( $id ) {
		$src = wp_get_attachment_image_url( $id, $size );
		if ( $src ) {
			return $src;
		}
	}
	$posts = get_posts(
		array(
			'post_type'      => 'bv_product',
			'posts_per_page' => 1,
			'tax_query'      => array( // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_tax_query
				array(
					'taxonomy' => 'bv_product_cat',
					'terms'    => $term->term_id,
				),
			),
			'meta_key'       => '_thumbnail_id', // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_meta_key
			'fields'         => 'ids',
		)
	);
	if ( $posts ) {
		return (string) get_the_post_thumbnail_url( $posts[0], $size );
	}
	return bv_demo_img( 'g-rack-neutral.jpg' );
}

/**
 * Text with {year} placeholder replaced.
 *
 * @param string $text Text.
 * @return string
 */
function bv_replace_year( $text ) {
	return str_replace( '{year}', gmdate( 'Y' ), (string) $text );
}
