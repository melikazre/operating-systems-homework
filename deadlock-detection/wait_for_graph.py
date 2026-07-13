import networkx as nx
import matplotlib.pyplot as plt

def get_user_input():
    num_processes = int(input("Enter the number of processes: "))
    num_resources = int(input("Enter the number of resources: "))

    processes = {}
    resources = {}

    for i in range(1, num_processes + 1):
        process_name = f"Process {i}"
        hold_resources = input(f"Enter the resources held by {process_name} (comma-separated, or 'none' if it holds no resources): ").split(',')
        hold_resources = [f"Resource {res.strip()}" for res in hold_resources if res.strip() != 'none']
        want_resources = input(f"Enter the resources requested by {process_name} (comma-separated, or 'none' if it requests no resources): ").split(',')
        want_resources = [f"Resource {res.strip()}" for res in want_resources if res.strip() != 'none']
        processes[process_name] = {
            'holds': hold_resources,
            'wants': want_resources
        }

    for i in range(1, num_resources + 1):
        resource_name = f"Resource {i}"
        resource_instances = int(input(f"Enter the number of instances for {resource_name}: "))
        resources[resource_name] = resource_instances

    return processes, resources

def construct_graph(processes, resources):
    graph = nx.DiGraph()
    resource_instance_map = {resource: instances for resource, instances in resources.items()}

    # Add resource nodes
    for resource, instances in resources.items():
        graph.add_node(resource, instances=instances)

    # Add process nodes and connect them to resources
    for process, info in processes.items():
        graph.add_node(process)
        for hold_resource in info['holds']:
            if hold_resource in resource_instance_map and resource_instance_map[hold_resource] > 0:
                graph.add_edge(hold_resource, process, label='holds')
                resource_instance_map[hold_resource] -= 1
            else:
                print(f"No available instances for {hold_resource} to be held by {process}")
        for want_resource in info['wants']:
            if want_resource in resource_instance_map:
                graph.add_edge(process, want_resource, label='wants')

    return graph

def detect_cycle(graph):
    try:
        cycle = list(nx.find_cycle(graph, orientation='original'))
        if cycle:
            print("Cycle found:", cycle)
            return True
    except nx.NetworkXNoCycle:
        return False
    return False

def visualize_graph(graph):
    pos = nx.spring_layout(graph)
    labels = nx.get_edge_attributes(graph, 'label')
    node_labels = {node: f"{node}\n(instances: {data['instances']})" if 'instances' in data else node for node, data in graph.nodes(data=True)}
    nx.draw(graph, pos, with_labels=True, labels=node_labels, node_color='lightblue', node_size=2000, font_size=10, font_weight='bold', arrows=True)
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)
    plt.show()

def main():
    processes, resources = get_user_input()
    graph = construct_graph(processes, resources)
    
    if detect_cycle(graph):
        print("Deadlock detected!")
        visualize_graph(graph)
    else:
        print("No deadlock detected.")
        visualize_graph(graph)

if __name__ == "__main__":
    main()
