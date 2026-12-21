<?php
/**
 * Blog sidebar.
 *
 * @package Bhama_Vision
 */

if ( ! is_active_sidebar( 'sidebar-blog' ) ) {
	return;
}
?>
<aside class="bv-layout__side widget-area" aria-label="<?php esc_attr_e( 'Sidebar', 'bhama-vision' ); ?>">
	<?php dynamic_sidebar( 'sidebar-blog' ); ?>
</aside>
