<?php

	add_action( 'wp_enqueue_scripts', 'growth_child_enqueue_styles' );
	function growth_child_enqueue_styles() {
 		  wp_enqueue_style( 'parent-style', get_template_directory_uri() . '/style.css' ); 
 	}

// Start added by MONEM

add_action( 'wp_enqueue_scripts', 'remove_unused_theme_scripts', 100 );
function remove_unused_theme_scripts() {
    wp_dequeue_script( 'html5shiv' );
    wp_deregister_script( 'html5shiv' );
    wp_dequeue_script( 'respond' );
    wp_deregister_script( 'respond' );
}


// Remove outdated and missing IE compatibility scripts
add_action( 'wp_enqueue_scripts', function() {
    wp_deregister_script( 'html5shiv' );
    wp_deregister_script( 'respond' );
}, 100 );


// End added by MONEM

// Search and AI visibility: person schema, services, FAQ, llms.txt, crawl hygiene.
if ( file_exists( get_stylesheet_directory() . '/inc/monem-seo.php' ) ) {
	require_once get_stylesheet_directory() . '/inc/monem-seo.php';
}

// Elementor 4.3 bundles the WordPress MCP Adapter, whose generic default server looks for abilities this site does not have
// and logs three errors on every REST request. Elementor's own MCP server and the Novamira connector are separate and unaffected.
add_filter( 'mcp_adapter_create_default_server', '__return_false' );

// Front-end speed: Theme Options changes clear the page cache.
if ( file_exists( get_stylesheet_directory() . '/inc/monem-perf.php' ) ) {
	require_once get_stylesheet_directory() . '/inc/monem-perf.php';
}
