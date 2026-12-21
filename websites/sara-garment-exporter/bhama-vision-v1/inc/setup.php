<?php
/**
 * Theme setup, assets, menus and widget areas.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Theme supports, menus, image sizes.
 */
function bv_setup() {
	load_theme_textdomain( 'bhama-vision', BV_DIR . '/languages' );

	add_theme_support( 'automatic-feed-links' );
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'customize-selective-refresh-widgets' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'align-wide' );
	add_theme_support( 'wp-block-styles' );
	add_theme_support( 'editor-styles' );
	add_editor_style( array( bv_fonts_url(), 'assets/css/editor.css' ) );
	add_theme_support(
		'html5',
		array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script', 'navigation-widgets' )
	);
	add_theme_support(
		'custom-logo',
		array(
			'height'      => 120,
			'width'       => 360,
			'flex-height' => true,
			'flex-width'  => true,
		)
	);
	add_theme_support(
		'custom-header',
		array(
			'default-image' => bv_demo_img( 'g-rack-earth.jpg' ),
			'width'         => 1920,
			'height'        => 600,
			'flex-height'   => true,
			'flex-width'    => true,
			'header-text'   => false,
		)
	);

	register_nav_menus(
		array(
			'primary' => __( 'Primary Menu', 'bhama-vision' ),
			'footer'  => __( 'Footer Quick Links', 'bhama-vision' ),
		)
	);

	add_image_size( 'bv-card', 640, 800, true );
	add_image_size( 'bv-wide', 1200, 720, true );
	add_image_size( 'bv-square', 600, 600, true );
}
add_action( 'after_setup_theme', 'bv_setup' );

/**
 * Content width for embeds.
 */
function bv_content_width() {
	$GLOBALS['content_width'] = apply_filters( 'bv_content_width', 820 );
}
add_action( 'after_setup_theme', 'bv_content_width', 0 );

/**
 * Google Fonts URL.
 *
 * @return string
 */
function bv_fonts_url() {
	return 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Jost:wght@300;400;500;600&display=swap';
}

/**
 * Front-end styles and scripts.
 */
function bv_assets() {
	wp_enqueue_style( 'bv-fonts', bv_fonts_url(), array(), null ); // phpcs:ignore WordPress.WP.EnqueuedResourceParameters.MissingVersion
	wp_enqueue_style( 'bv-main', BV_URI . '/assets/css/main.css', array(), BV_VERSION );
	wp_add_inline_style( 'bv-main', bv_dynamic_css() );

	wp_enqueue_script( 'bv-main', BV_URI . '/assets/js/main.js', array(), BV_VERSION, array( 'strategy' => 'defer', 'in_footer' => true ) );

	if ( is_singular() && comments_open() && get_option( 'thread_comments' ) ) {
		wp_enqueue_script( 'comment-reply' );
	}
}
add_action( 'wp_enqueue_scripts', 'bv_assets' );

/**
 * Preconnect to Google Fonts.
 *
 * @param array  $urls          URLs.
 * @param string $relation_type Relation.
 * @return array
 */
function bv_resource_hints( $urls, $relation_type ) {
	if ( 'preconnect' === $relation_type ) {
		$urls[] = 'https://fonts.googleapis.com';
		$urls[] = array(
			'href'        => 'https://fonts.gstatic.com',
			'crossorigin' => 'anonymous',
		);
	}
	return $urls;
}
add_filter( 'wp_resource_hints', 'bv_resource_hints', 10, 2 );

/**
 * CSS variables from Customizer colours.
 *
 * @return string
 */
function bv_dynamic_css() {
	$vars = array(
		'--bv-primary' => bv_opt( 'color_primary' ),
		'--bv-accent'  => bv_opt( 'color_accent' ),
		'--bv-dark'    => bv_opt( 'color_dark' ),
		'--bv-light'   => bv_opt( 'color_light' ),
	);
	$css = ':root{';
	foreach ( $vars as $name => $value ) {
		$value = sanitize_hex_color( $value );
		if ( $value ) {
			$css .= $name . ':' . $value . ';';
		}
	}
	$css .= '}';
	return $css;
}

/**
 * Widget areas.
 */
function bv_widgets_init() {
	$common = array(
		'before_widget' => '<section id="%1$s" class="widget %2$s">',
		'after_widget'  => '</section>',
		'before_title'  => '<h3 class="widget-title">',
		'after_title'   => '</h3>',
	);

	register_sidebar(
		array_merge(
			$common,
			array(
				'name'        => __( 'Blog Sidebar', 'bhama-vision' ),
				'id'          => 'sidebar-blog',
				'description' => __( 'Shown beside blog posts and archives.', 'bhama-vision' ),
			)
		)
	);
}
add_action( 'widgets_init', 'bv_widgets_init' );

/**
 * Body classes.
 *
 * @param array $classes Classes.
 * @return array
 */
function bv_body_classes( $classes ) {
	if ( is_front_page() && bv_opt( 'hero_enable' ) ) {
		$classes[] = 'bv-has-hero';
	}
	if ( ! is_active_sidebar( 'sidebar-blog' ) ) {
		$classes[] = 'bv-no-sidebar';
	}
	return $classes;
}
add_filter( 'body_class', 'bv_body_classes' );

/**
 * Shorter excerpts.
 *
 * @return int
 */
function bv_excerpt_length() {
	return 22;
}
add_filter( 'excerpt_length', 'bv_excerpt_length' );

/**
 * Excerpt "more" string.
 *
 * @return string
 */
function bv_excerpt_more() {
	return '&hellip;';
}
add_filter( 'excerpt_more', 'bv_excerpt_more' );

/**
 * Menu fallback when no menu is assigned.
 *
 * @param array $args Menu args.
 */
function bv_menu_fallback( $args = array() ) {
	$class = isset( $args['menu_class'] ) ? $args['menu_class'] : 'bv-menu';
	echo '<ul class="' . esc_attr( $class ) . '">';
	echo '<li><a href="' . esc_url( home_url( '/' ) ) . '">' . esc_html__( 'Home', 'bhama-vision' ) . '</a></li>';
	foreach ( get_pages( array( 'sort_column' => 'menu_order', 'parent' => 0, 'number' => 6 ) ) as $page ) {
		if ( (int) get_option( 'page_on_front' ) === $page->ID ) {
			continue;
		}
		echo '<li><a href="' . esc_url( get_permalink( $page ) ) . '">' . esc_html( $page->post_title ) . '</a></li>';
	}
	echo '<li><a href="' . esc_url( get_post_type_archive_link( 'bv_product' ) ) . '">' . esc_html__( 'Products', 'bhama-vision' ) . '</a></li>';
	echo '</ul>';
}

/**
 * Add a dropdown toggle button to menu items with children (mobile).
 *
 * @param string   $output Item output.
 * @param WP_Post  $item   Item.
 * @param int      $depth  Depth.
 * @param stdClass $args   Args.
 * @return string
 */
function bv_menu_toggle( $output, $item, $depth, $args ) {
	if ( isset( $args->theme_location ) && 'primary' === $args->theme_location && in_array( 'menu-item-has-children', (array) $item->classes, true ) ) {
		$output .= '<button class="bv-submenu-toggle" aria-expanded="false" aria-label="' . esc_attr__( 'Show submenu', 'bhama-vision' ) . '">' . bv_icon( 'chevron-d', 16 ) . '</button>';
	}
	return $output;
}
add_filter( 'walker_nav_menu_start_el', 'bv_menu_toggle', 10, 4 );

/**
 * Products archive: 12 per page, manual order first.
 *
 * @param WP_Query $query Query.
 */
function bv_product_query( $query ) {
	if ( is_admin() || ! $query->is_main_query() ) {
		return;
	}
	if ( $query->is_post_type_archive( 'bv_product' ) || $query->is_tax( 'bv_product_cat' ) ) {
		$query->set( 'posts_per_page', 12 );
		$query->set( 'orderby', array( 'menu_order' => 'ASC', 'date' => 'DESC' ) );
	}
}
add_action( 'pre_get_posts', 'bv_product_query' );

/**
 * Include products in site search results.
 *
 * @param WP_Query $query Query.
 */
function bv_search_products( $query ) {
	if ( ! is_admin() && $query->is_main_query() && $query->is_search() && ! $query->get( 'post_type' ) ) {
		$query->set( 'post_type', array( 'post', 'page', 'bv_product' ) );
	}
}
add_action( 'pre_get_posts', 'bv_search_products' );
