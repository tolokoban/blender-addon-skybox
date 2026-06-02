import bpy


def setup_depth():
    """Enable mist pass and set up compositor for 16-bit grayscale PNG output.
    Returns state dict to pass to teardown_depth."""
    scene = bpy.context.scene
    view_layer = bpy.context.view_layer

    state = {
        'original_use_mist': view_layer.use_pass_mist,
        'original_node_group': scene.compositing_node_group,
    }

    view_layer.use_pass_mist = True

    # Create a compositor node tree for depth output
    tree_name = '_skybox_depth_compositor'
    if tree_name in bpy.data.node_groups:
        tree = bpy.data.node_groups[tree_name]
        tree.nodes.clear()
    else:
        tree = bpy.data.node_groups.new(tree_name, 'CompositorNodeTree')

    rl_node = tree.nodes.new('CompositorNodeRLayers')
    output_node = tree.nodes.new('CompositorNodeOutputFile')
    output_node.format.file_format = 'PNG'
    output_node.format.color_mode = 'BW'
    output_node.format.color_depth = '16'
    tree.links.new(rl_node.outputs['Mist'], output_node.inputs[0])

    scene.compositing_node_group = tree
    state['output_node'] = output_node
    return state


def render_depth_face(state, name):
    """Render a single depth map for the given face name."""
    output_node = state['output_node']
    output_node.base_path = bpy.path.abspath('//Skybox/')
    output_node.file_slots[0].path = f"{name}.depth"
    bpy.ops.render.render()


def teardown_depth(state):
    """Restore original compositor and mist pass settings."""
    scene = bpy.context.scene
    view_layer = bpy.context.view_layer

    scene.compositing_node_group = state['original_node_group']
    view_layer.use_pass_mist = state['original_use_mist']

    # Remove temporary node tree
    tree_name = '_skybox_depth_compositor'
    if tree_name in bpy.data.node_groups:
        bpy.data.node_groups.remove(bpy.data.node_groups[tree_name])
