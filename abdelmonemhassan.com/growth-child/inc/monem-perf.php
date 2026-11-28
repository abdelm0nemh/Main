<?php
/**
 * Abdelmonem Hassan: front-end speed.
 *
 * Changes made in Theme Options (Redux) clear the page cache, so they reach visitors straight away.
 * (The title banner image itself is set in Theme Options; its file was recompressed from 483 KB to a light WebP.)
 *
 * @package growth-child
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'update_option_growth_opt',
	function () {
		if ( function_exists( 'rocket_clean_domain' ) ) {
			rocket_clean_domain();
		}
	}
);

/*
 * Growth Core asks for growth/assets/css/font-awesome-5-pro.css, a file the theme never shipped, so every page made a
 * failing stylesheet request. The icons come from the theme's font-awesome-5.min.css. Skip the request while the file is
 * missing; the Elementor editor keeps its own handling.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		if ( file_exists( get_theme_file_path( '/assets/css/font-awesome-5-pro.css' ) ) ) {
			return;
		}
		if ( class_exists( 'Elementor\Plugin' ) && \Elementor\Plugin::$instance->preview->is_preview_mode() ) {
			return;
		}
		wp_dequeue_style( 'font-awesome-5-pro' );
	},
	999
);
