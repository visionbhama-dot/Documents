<?php
/**
 * One-click demo content: collections, products, testimonials, pages, menus
 * and blog posts using the images bundled with the theme.
 *
 * Run from Appearance > Bhama Vision Setup. Safe to run once; it never deletes
 * existing content.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Import a bundled image into the Media Library (cached by file name).
 *
 * @param string $file File name in assets/images/demo.
 * @param string $alt  Alt text.
 * @return int Attachment ID or 0.
 */
function bv_demo_attachment( $file, $alt = '' ) {
	$map = get_option( 'bv_demo_attachments', array() );
	if ( isset( $map[ $file ] ) && get_post( $map[ $file ] ) ) {
		return (int) $map[ $file ];
	}

	$path = BV_DIR . '/assets/images/demo/' . $file;
	if ( ! file_exists( $path ) ) {
		return 0;
	}

	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';

	$tmp = wp_tempnam( $file );
	if ( ! $tmp || ! copy( $path, $tmp ) ) {
		return 0;
	}
	$id = media_handle_sideload(
		array(
			'name'     => 'sara-' . $file,
			'tmp_name' => $tmp,
		),
		0,
		$alt
	);
	if ( is_wp_error( $id ) ) {
		wp_delete_file( $tmp );
		return 0;
	}
	if ( $alt ) {
		update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	}
	$map[ $file ] = $id;
	update_option( 'bv_demo_attachments', $map, false );
	return (int) $id;
}

/**
 * Create a page if one with this slug does not exist.
 *
 * @param string $slug     Slug.
 * @param string $title    Title.
 * @param string $content  Content.
 * @param string $template Page template.
 * @return int Page ID.
 */
function bv_demo_page( $slug, $title, $content = '', $template = '' ) {
	$existing = get_page_by_path( $slug );
	if ( $existing ) {
		return (int) $existing->ID;
	}
	$id = wp_insert_post(
		array(
			'post_type'    => 'page',
			'post_status'  => 'publish',
			'post_name'    => $slug,
			'post_title'   => $title,
			'post_content' => $content,
		)
	);
	if ( $id && ! is_wp_error( $id ) && $template ) {
		update_post_meta( $id, '_wp_page_template', $template );
	}
	return is_wp_error( $id ) ? 0 : (int) $id;
}

/**
 * Paragraph blocks from an array of strings.
 *
 * @param array $paragraphs Paragraphs. Strings starting with "## " become headings.
 * @return string
 */
function bv_blocks( $paragraphs ) {
	$out = '';
	foreach ( $paragraphs as $p ) {
		if ( 0 === strpos( $p, '## ' ) ) {
			$out .= "<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">" . esc_html( substr( $p, 3 ) ) . "</h2>\n<!-- /wp:heading -->\n\n";
		} elseif ( 0 === strpos( $p, '- ' ) ) {
			$items = array_map( 'trim', explode( "\n- ", substr( $p, 2 ) ) );
			$out  .= "<!-- wp:list -->\n<ul class=\"wp-block-list\">";
			foreach ( $items as $item ) {
				$out .= "<!-- wp:list-item -->\n<li>" . esc_html( $item ) . "</li>\n<!-- /wp:list-item -->";
			}
			$out .= "</ul>\n<!-- /wp:list -->\n\n";
		} else {
			$out .= "<!-- wp:paragraph -->\n<p>" . esc_html( $p ) . "</p>\n<!-- /wp:paragraph -->\n\n";
		}
	}
	return $out;
}

/**
 * Run the demo import.
 *
 * @return array Summary counts.
 */
function bv_run_demo_import() {
	if ( function_exists( 'set_time_limit' ) ) {
		@set_time_limit( 300 ); // phpcs:ignore WordPress.PHP.NoSilencedErrors.Discouraged
	}
	bv_register_types();
	$summary = array(
		'products'     => 0,
		'collections'  => 0,
		'testimonials' => 0,
		'pages'        => 0,
		'posts'        => 0,
	);

	// Collections.
	$collections = array(
		'silk-sarees'    => array( __( 'Silk Sarees', 'bhama-vision' ), __( 'Banarasi, Kanjivaram-style and tissue silk sarees with rich zari work.', 'bhama-vision' ), 'p-pink-silk-saree.jpg' ),
		'suits-kurtis'   => array( __( 'Suits & Kurtis', 'bhama-vision' ), __( 'Anarkalis, kurti sets and salwar suits in cotton, rayon and georgette.', 'bhama-vision' ), 'p-ivory-anarkali.jpg' ),
		'western-wear'   => array( __( "Women's Western Wear", 'bhama-vision' ), __( 'Dresses, maxis and resort wear for modern wardrobes.', 'bhama-vision' ), 'p-emerald-maxi.jpg' ),
		'menswear'       => array( __( 'Menswear', 'bhama-vision' ), __( 'Suits, shirts, co-ords and essentials for men.', 'bhama-vision' ), 'p-blue-check-suit.jpg' ),
		'denim'          => array( __( 'Denim', 'bhama-vision' ), __( 'Jeans and denim staples in multiple washes and fits.', 'bhama-vision' ), 'p-denim-stack.jpg' ),
		'knitwear'       => array( __( 'Knitwear', 'bhama-vision' ), __( 'Sweaters and winter knits in soft yarns.', 'bhama-vision' ), 'p-knitwear.jpg' ),
	);
	$term_ids = array();
	$order    = 0;
	foreach ( $collections as $slug => $c ) {
		$term = term_exists( $slug, 'bv_product_cat' );
		if ( ! $term ) {
			$term = wp_insert_term( $c[0], 'bv_product_cat', array( 'slug' => $slug, 'description' => $c[1] ) );
			if ( is_wp_error( $term ) ) {
				continue;
			}
			++$summary['collections'];
		}
		$tid               = (int) $term['term_id'];
		$term_ids[ $slug ] = $tid;
		$img               = bv_demo_attachment( $c[2], $c[0] );
		if ( $img && ! get_term_meta( $tid, '_bv_image', true ) ) {
			update_term_meta( $tid, '_bv_image', $img );
		}
		update_term_meta( $tid, '_bv_order', $order++ );
	}

	// Products: title, collection, image, excerpt, details, featured, gallery.
	$moq      = __( '50 pieces per design', 'bhama-vision' );
	$products = array(
		array( 'Rani Pink Banarasi Silk Saree', 'silk-sarees', 'p-pink-silk-saree.jpg', 'Woven Banarasi-style silk saree in rani pink with a contrast gold zari border and pallu. Comes with an unstitched blouse piece.', array( 'SGE-SR-101', 'Art silk with zari weave', 'Free size, 5.5 m + 0.8 m blouse', 'Rani Pink, Magenta, Royal Blue, Emerald', $moq, '20–30 days' ), true, array( 'p-mint-tissue-saree.jpg', 'about-saree.jpg' ) ),
		array( 'Noir Kanjivaram-Style Silk Saree', 'silk-sarees', 'p-black-silk-saree.jpg', 'An elegant black silk saree with a silver-grey zari border, inspired by South Indian temple weaves.', array( 'SGE-SR-102', 'Soft silk with zari border', 'Free size, 5.5 m + 0.8 m blouse', 'Black, Wine, Bottle Green', $moq, '20–30 days' ), true, array( 'p-pink-silk-saree.jpg' ) ),
		array( 'Mint Tissue Silk Saree', 'silk-sarees', 'p-mint-tissue-saree.jpg', 'Lightweight tissue silk saree in soft mint with a delicate woven border, ideal for festive and wedding wear.', array( 'SGE-SR-103', 'Tissue silk', 'Free size, 5.5 m + 0.8 m blouse', 'Mint, Peach, Ivory, Lilac', $moq, '20–30 days' ), true, array() ),
		array( 'Crimson Bridal Silk Saree', 'silk-sarees', 'about-saree.jpg', 'Rich crimson silk saree with heavy gold zari, made for bridal and festive collections.', array( 'SGE-SR-104', 'Pure silk blend with zari', 'Free size, 6.3 m with blouse', 'Crimson, Maroon, Orange', __( '30 pieces per design', 'bhama-vision' ), '25–35 days' ), false, array() ),
		array( 'Emerald Printed Kurti Set', 'suits-kurtis', 'p-green-kurti-set.jpg', 'Straight-cut printed kurti with palazzo and dupatta in a vivid emerald and multicolour palette.', array( 'SGE-KS-201', 'Rayon / cotton blend', 'S, M, L, XL, XXL', 'Emerald, Fuchsia, Navy', __( '60 sets per design', 'bhama-vision' ), '15–25 days' ), true, array( 'p-mustard-kaftan.jpg' ) ),
		array( 'Ivory Chikankari Anarkali', 'suits-kurtis', 'p-ivory-anarkali.jpg', 'Flowing ivory anarkali with tonal chikankari-style embroidery and a sheer dupatta.', array( 'SGE-KS-202', 'Georgette with thread embroidery', 'XS – 3XL', 'Ivory, Powder Blue, Blush', __( '40 sets per design', 'bhama-vision' ), '20–30 days' ), true, array() ),
		array( 'Mustard Embroidered Kaftan Kurta', 'suits-kurtis', 'p-mustard-kaftan.jpg', 'Relaxed-fit mustard kaftan kurta with hand-embroidered motifs, easy to style for day or evening.', array( 'SGE-KS-203', 'Viscose crepe', 'Free size / S – XL', 'Mustard, Teal, Rust', $moq, '15–25 days' ), false, array() ),
		array( 'Emerald Flowy Maxi Dress', 'western-wear', 'p-emerald-maxi.jpg', 'A V-neck tiered maxi dress with full sleeves and a soft drape that moves beautifully.', array( 'SGE-WW-301', 'Viscose georgette', 'XS – XL', 'Emerald, Black, Rust', __( '100 pieces per colour', 'bhama-vision' ), '20–30 days' ), true, array( 'p-coral-resort-dress.jpg' ) ),
		array( 'Coral Resort Dress', 'western-wear', 'p-coral-resort-dress.jpg', 'Breezy coral midi dress with a relaxed fit for resort and summer collections.', array( 'SGE-WW-302', 'Cotton voile', 'XS – XL', 'Coral, Sky, White', __( '100 pieces per colour', 'bhama-vision' ), '20–30 days' ), false, array() ),
		array( 'Wine Corduroy Shirt Dress', 'western-wear', 'p-wine-shirt-dress.jpg', 'Button-front corduroy shirt dress with a gathered skirt, made for autumn ranges.', array( 'SGE-WW-303', 'Cotton corduroy', 'XS – XL', 'Wine, Olive, Camel', __( '100 pieces per colour', 'bhama-vision' ), '25–35 days' ), false, array() ),
		array( 'Blue Check Three-Piece Suit', 'menswear', 'p-blue-check-suit.jpg', 'Tailored three-piece suit in a blue windowpane check, with jacket, waistcoat and trousers.', array( 'SGE-MW-401', 'Poly-viscose suiting', '36 – 46', 'Blue Check, Charcoal, Navy', __( '50 suits per design', 'bhama-vision' ), '25–35 days' ), true, array( 'p-smart-casual-set.jpg' ) ),
		array( 'Smart Casual Coordinates Set', 'menswear', 'p-smart-casual-set.jpg', 'A ready-to-merchandise set: chinos, oxford shirt and unstructured blazer.', array( 'SGE-MW-402', 'Cotton / linen blends', 'S – XXL', 'Beige, Indigo, White', __( '100 pieces per style', 'bhama-vision' ), '20–30 days' ), false, array() ),
		array( 'Premium Cotton Crew T-Shirts', 'menswear', 'p-cotton-tees.jpg', 'Everyday crew-neck T-shirts in combed cotton, available for private label with your tags and packing.', array( 'SGE-MW-403', '100% combed cotton, 180 GSM', 'S – 3XL', __( '20+ solid colours', 'bhama-vision' ), __( '300 pieces per colour', 'bhama-vision' ), '15–20 days' ), false, array() ),
		array( 'Classic Indigo Denim Range', 'denim', 'p-denim-stack.jpg', 'Core denim range in light, mid and dark washes, built for consistent fits across sizes.', array( 'SGE-DN-501', '12 oz cotton-stretch denim', '28 – 40', __( 'Light, Mid, Dark, Black wash', 'bhama-vision' ), __( '200 pieces per wash', 'bhama-vision' ), '25–35 days' ), true, array( 'p-denim-jeans.jpg' ) ),
		array( 'Five-Pocket Stretch Jeans', 'denim', 'p-denim-jeans.jpg', 'Classic five-pocket jeans with comfort stretch, branded trims and custom wash options.', array( 'SGE-DN-502', '11 oz stretch denim', '28 – 40', __( 'Indigo, Stone, Black', 'bhama-vision' ), __( '200 pieces per wash', 'bhama-vision' ), '25–35 days' ), false, array() ),
		array( 'Cable Knit Winter Collection', 'knitwear', 'p-knitwear.jpg', 'Soft cable-knit sweaters and cardigans in seasonal shades.', array( 'SGE-KN-601', 'Acrylic-wool blend', 'S – XL', __( 'Blush, Oatmeal, Charcoal', 'bhama-vision' ), __( '150 pieces per colour', 'bhama-vision' ), '30–40 days' ), false, array() ),
	);

	$menu_order = 0;
	foreach ( $products as $p ) {
		$slug = sanitize_title( $p[0] );
		if ( get_page_by_path( $slug, OBJECT, 'bv_product' ) ) {
			continue;
		}
		$content = bv_blocks(
			array(
				$p[3],
				__( 'Every design can be customised in colour, fabric and size range, and supplied with your own labels and packaging. Contact us for the current price list, sampling and delivery timelines.', 'bhama-vision' ),
				'## ' . __( 'Highlights', 'bhama-vision' ),
				'- ' . implode( "\n- ", array( __( 'Quality-checked before dispatch', 'bhama-vision' ), __( 'Private label and custom packing available', 'bhama-vision' ), __( 'Export documentation handled', 'bhama-vision' ) ) ),
			)
		);
		$id = wp_insert_post(
			array(
				'post_type'    => 'bv_product',
				'post_status'  => 'publish',
				'post_title'   => $p[0],
				'post_name'    => $slug,
				'post_excerpt' => $p[3],
				'post_content' => $content,
				'menu_order'   => $menu_order++,
			)
		);
		if ( ! $id || is_wp_error( $id ) ) {
			continue;
		}
		++$summary['products'];
		if ( isset( $term_ids[ $p[1] ] ) ) {
			wp_set_object_terms( $id, array( $term_ids[ $p[1] ] ), 'bv_product_cat' );
		}
		$thumb = bv_demo_attachment( $p[2], $p[0] );
		if ( $thumb ) {
			set_post_thumbnail( $id, $thumb );
		}
		$keys = array( 'code', 'fabric', 'sizes', 'colors', 'moq', 'lead_time' );
		foreach ( $keys as $i => $key ) {
			update_post_meta( $id, '_bv_' . $key, $p[4][ $i ] );
		}
		update_post_meta( $id, '_bv_price', __( 'On request', 'bhama-vision' ) );
		update_post_meta( $id, '_bv_origin', __( 'Made in India', 'bhama-vision' ) );
		update_post_meta( $id, '_bv_featured', $p[5] ? '1' : '' );
		$gallery = array();
		foreach ( $p[6] as $g ) {
			$gid = bv_demo_attachment( $g );
			if ( $gid ) {
				$gallery[] = $gid;
			}
		}
		update_post_meta( $id, '_bv_gallery', implode( ',', $gallery ) );
	}

	// Testimonials (sample text: replace with real client feedback).
	$testimonials = array(
		array( 'Ananya Mehta', 'Boutique Owner', 'Mumbai, India', 'The silk sarees were exactly as sampled and the finishing was excellent. Communication on WhatsApp made re-ordering very easy.' ),
		array( 'Rachel Thompson', 'Buyer, Fashion Retail', 'London, UK', 'We have worked on several private label runs together. Packing, labelling and paperwork were always in order and shipments arrived on time.' ),
		array( 'Omar Al-Farsi', 'Wholesale Distributor', 'Dubai, UAE', 'Good range of ethnic wear at fair prices, with flexible minimum quantities for new designs. A dependable supplier for our stores.' ),
	);
	foreach ( $testimonials as $i => $t ) {
		if ( bv_find_post_by_title( $t[0], 'bv_testimonial' ) ) {
			continue;
		}
		$id = wp_insert_post(
			array(
				'post_type'    => 'bv_testimonial',
				'post_status'  => 'publish',
				'post_title'   => $t[0],
				'post_content' => $t[3],
				'menu_order'   => $i,
			)
		);
		if ( $id && ! is_wp_error( $id ) ) {
			update_post_meta( $id, '_bv_role', $t[1] );
			update_post_meta( $id, '_bv_location', $t[2] );
			update_post_meta( $id, '_bv_rating', 5 );
			++$summary['testimonials'];
		}
	}

	// Pages.
	$before = (int) wp_count_posts( 'page' )->publish;
	$home   = bv_demo_page( 'home', __( 'Home', 'bhama-vision' ) );
	$about  = bv_demo_page(
		'about-us',
		__( 'About Us', 'bhama-vision' ),
		bv_blocks(
			array(
				"SaRa's Garment Exporter is a New Delhi based supplier of Indian ethnic wear and contemporary garments. From our showroom at Vardhman Plus Citi Mall in Dwarka, we work with retailers, wholesalers and fashion labels in India and abroad.",
				'Our range covers silk sarees, suits and kurtis, western wear, menswear, denim and knitwear. We work closely with weavers, embroiderers and production units, and we check every order before it leaves us.',
				'## ' . __( 'What we offer', 'bhama-vision' ),
				'- ' . implode( "\n- ", array( 'Ready designs and seasonal collections', 'Custom design development and sampling', 'Private label with your tags, labels and packaging', 'Export packing and documentation support' ) ),
			)
		),
		'page-templates/template-about.php'
	);
	$contact = bv_demo_page(
		'contact-us',
		__( 'Contact Us', 'bhama-vision' ),
		bv_blocks( array( 'Visit our showroom in Dwarka, call or WhatsApp us, or send an enquiry using the form. We reply to every message.' ) ),
		'page-templates/template-contact.php'
	);
	$blog = bv_demo_page( 'blog', __( 'Blog', 'bhama-vision' ) );
	$summary['pages'] = max( 0, (int) wp_count_posts( 'page' )->publish - $before );

	if ( $home && 'page' !== get_option( 'show_on_front' ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $home );
		if ( $blog ) {
			update_option( 'page_for_posts', $blog );
		}
	}

	// Blog posts.
	$cat = term_exists( 'industry-insights', 'category' );
	if ( ! $cat ) {
		$cat = wp_insert_term( __( 'Industry Insights', 'bhama-vision' ), 'category', array( 'slug' => 'industry-insights' ) );
	}
	$cat_id = is_wp_error( $cat ) ? 0 : (int) $cat['term_id'];
	$posts  = array(
		array(
			'How to Choose the Right Garment Export Partner in India',
			'export-warehouse.jpg',
			array(
				'Finding a reliable garment supplier is one of the most important decisions for any retailer or fashion label. Here is what to look for before placing your first order.',
				'## Check samples, not just photos',
				'Always ask for physical samples. They show you the real fabric hand-feel, stitching quality and finishing that photos cannot.',
				'## Ask about quality control',
				'A good exporter inspects measurements, stitching and packing before dispatch, and can tell you exactly how they do it.',
				'## Agree timelines in writing',
				'Confirm sampling time, production lead time and shipping method up front, so everyone plans around the same dates.',
			),
		),
		array(
			'Caring for Silk Sarees: A Simple Guide',
			'about-saree.jpg',
			array(
				'Silk sarees can last for generations with the right care. These simple habits keep the colour, sheen and zari looking new.',
				'## Dry clean the first wash',
				'For heavy zari and rich colours, dry cleaning is the safest choice, especially for the first few washes.',
				'## Store in soft cotton or muslin',
				'Wrap sarees in cotton cloth instead of plastic so the silk can breathe, and refold them every few months to avoid permanent creases.',
				'## Keep away from direct sunlight',
				'Sunlight fades natural dyes. Store sarees in a dark, dry wardrobe with a few neem leaves or cedar balls.',
			),
		),
		array(
			'Private Label Clothing: From Idea to Shipment',
			'about-design.jpg',
			array(
				'Launching your own clothing label is easier with a manufacturing partner who handles the details. This is how a typical private label order works.',
				'## 1. Brief and tech pack',
				'Share sketches, reference images, fabrics and size charts. We help turn them into a clear tech pack.',
				'## 2. Sampling',
				'We create proto and fit samples and refine them with your feedback.',
				'## 3. Production and branding',
				'Bulk production includes your woven labels, hang tags and packaging.',
				'## 4. Quality check and dispatch',
				'Final inspection, export packing and shipping documents complete the process.',
			),
		),
	);
	foreach ( $posts as $i => $p ) {
		if ( get_page_by_path( sanitize_title( $p[0] ), OBJECT, 'post' ) ) {
			continue;
		}
		$id = wp_insert_post(
			array(
				'post_type'     => 'post',
				'post_status'   => 'publish',
				'post_title'    => $p[0],
				'post_content'  => bv_blocks( $p[2] ),
				'post_excerpt'  => $p[2][0],
				'post_category' => $cat_id ? array( $cat_id ) : array(),
				'post_date'     => gmdate( 'Y-m-d H:i:s', time() - ( $i + 1 ) * DAY_IN_SECONDS * 5 ),
			)
		);
		if ( $id && ! is_wp_error( $id ) ) {
			$thumb = bv_demo_attachment( $p[1], $p[0] );
			if ( $thumb ) {
				set_post_thumbnail( $id, $thumb );
			}
			++$summary['posts'];
		}
	}

	// Menus.
	$locations = get_theme_mod( 'nav_menu_locations', array() );
	if ( empty( $locations['primary'] ) ) {
		$menu_id = wp_create_nav_menu( __( 'Main Menu', 'bhama-vision' ) );
		if ( ! is_wp_error( $menu_id ) ) {
			wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-title' => __( 'Home', 'bhama-vision' ), 'menu-item-url' => home_url( '/' ), 'menu-item-status' => 'publish', 'menu-item-type' => 'custom' ) );
			if ( $about ) {
				wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-object-id' => $about, 'menu-item-object' => 'page', 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ) );
			}
			$products_item = wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-title' => __( 'Products', 'bhama-vision' ), 'menu-item-object' => 'bv_product', 'menu-item-type' => 'post_type_archive', 'menu-item-status' => 'publish' ) );
			foreach ( $term_ids as $tid ) {
				wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-object-id' => $tid, 'menu-item-object' => 'bv_product_cat', 'menu-item-type' => 'taxonomy', 'menu-item-parent-id' => is_wp_error( $products_item ) ? 0 : $products_item, 'menu-item-status' => 'publish' ) );
			}
			if ( $blog ) {
				wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-object-id' => $blog, 'menu-item-object' => 'page', 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ) );
			}
			if ( $contact ) {
				wp_update_nav_menu_item( $menu_id, 0, array( 'menu-item-object-id' => $contact, 'menu-item-object' => 'page', 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ) );
			}
			$locations['primary'] = $menu_id;
		}
	}
	if ( empty( $locations['footer'] ) ) {
		$footer_id = wp_create_nav_menu( __( 'Footer Quick Links', 'bhama-vision' ) );
		if ( ! is_wp_error( $footer_id ) ) {
			foreach ( array( $about, $blog, $contact ) as $pid ) {
				if ( $pid ) {
					wp_update_nav_menu_item( $footer_id, 0, array( 'menu-item-object-id' => $pid, 'menu-item-object' => 'page', 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ) );
				}
			}
			wp_update_nav_menu_item( $footer_id, 0, array( 'menu-item-title' => __( 'All Products', 'bhama-vision' ), 'menu-item-object' => 'bv_product', 'menu-item-type' => 'post_type_archive', 'menu-item-status' => 'publish' ) );
			$privacy = (int) get_option( 'wp_page_for_privacy_policy' );
			if ( $privacy && 'publish' === get_post_status( $privacy ) ) {
				wp_update_nav_menu_item( $footer_id, 0, array( 'menu-item-object-id' => $privacy, 'menu-item-object' => 'page', 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ) );
			}
			$locations['footer'] = $footer_id;
		}
	}
	set_theme_mod( 'nav_menu_locations', $locations );

	if ( ! get_option( 'blogdescription' ) || 'Just another WordPress site' === get_option( 'blogdescription' ) ) {
		update_option( 'blogdescription', __( 'Manufacturer & exporter of silk sarees, ethnic wear and contemporary garments from New Delhi, India.', 'bhama-vision' ) );
	}

	flush_rewrite_rules();
	update_option( 'bv_demo_imported', time(), false );

	return $summary;
}

/**
 * Find a post by exact title (replacement for deprecated get_page_by_title).
 *
 * @param string $title     Title.
 * @param string $post_type Post type.
 * @return int Post ID or 0.
 */
function bv_find_post_by_title( $title, $post_type ) {
	$q = new WP_Query(
		array(
			'post_type'              => $post_type,
			'title'                  => $title,
			'post_status'            => 'any',
			'posts_per_page'         => 1,
			'fields'                 => 'ids',
			'no_found_rows'          => true,
			'update_post_meta_cache' => false,
		)
	);
	return $q->posts ? (int) $q->posts[0] : 0;
}
