import time

with open('input_day16.txt') as f_in:
    data = f_in.read()
lines = data.split('\n')[:-1]

with open('test_day16.txt') as f_in:
    data = f_in.read()
test_lines = data.split('\n')[:-1]

f = open('print_test.txt', 'w')

#lines = test_lines

class ValveNode():
    def __init__(self,name):
        self.name = name
        self.rate = None
        self.paths_to = []

    def __str__(self):
        print_str = f'Valve {self.name}, flow = {self.rate}, connected to: {self.paths_to}'
        return print_str

    def __repr__(self):
        return self.name

    def addPath(self,valve_node):
        self.paths_to.append(valve_node)

    def addRate(self,valve_rate):
        self.rate = valve_rate

valve_node_network = []
nodes_worth_visiting = []
not_worth_visiting = []
starting_node = None

def NodeNetworkConstructor():
    global starting_node
    for line in lines:
        split_line = line.split()
        current_node = ValveNode(split_line[1])
        current_rate = int(split_line[4].strip(';').split('=')[1])
        current_node.addRate(current_rate)
        valve_node_network.append(current_node)
        if current_node.name == 'AA':
            starting_node = current_node
        if current_rate>0:
            nodes_worth_visiting.append(current_node)
        else:
            not_worth_visiting.append(current_node)
    for i,line in enumerate(lines):
        split_line = line.split()
        current_node = valve_node_network[i]
        connected_nodes = [elt.strip(',') for elt in split_line[9:]]

        for valve_node_name in connected_nodes:
            for valve_node in valve_node_network:
                if valve_node.name != valve_node_name:
                    continue
                else:
                    current_node.addPath(valve_node)


NodeNetworkConstructor()

def initializeDistances(valve_node_network):
    distance_dict = {}
    for first_node in valve_node_network:
        for second_node in valve_node_network:
            if first_node == second_node:
                distance_dict[(first_node.name,second_node.name)] = 0
            else:
                distance_dict[(first_node.name,second_node.name)] = float('inf')
                distance_dict[(second_node.name,first_node.name)] = float('inf')
    return distance_dict


def populateDistanceDict(dist_dict,start,nodes_checked,current=None,dist=1):

    start_name = start.name

    if current == None:
        current=start

    #print(f'called populate dict with: start = {start.name},current = {current.name}, dist = {dist}')

    for node in current.paths_to:
        node_name = node.name

        if node in nodes_checked:
            # next target has been checked before
            # update dist (if found better)
            if dist<dist_dict[(start_name,node_name)]:
                #print(f'Already visited this node but found a better path!')
                #print(f'Old dist = {dist_dict[(start_name,node_name)]}')
                #print(f'New dist = {dist}')
                dist_dict[(start_name,node_name)] = dist
                dist_dict[(node_name,start_name)] = dist
                # call function again to allow for improving other distances
                populateDistanceDict(dist_dict,start,nodes_checked,node,dist+1)
            else:
                #print(f'Current distance: {dist} to the next node: {node_name}')
                #print(f'is NOT an improvement on {dist_dict[(start_name,node_name)]} so skipping {node_name}')
                continue
        else:
            # update next node as checked
            nodes_checked.append(node)
            # if improvement on previous distance...
            if dist<dist_dict[(start_name,node_name)]:
                #print(f'Found improvement for a path: {start_name} --> {node_name}')
                #print(f'Old dist = {distance_dict[(start_name,node_name)]} New dist = {dist}')
                dist_dict[(start_name,node_name)] = dist
                dist_dict[(node_name,start_name)] = dist
                populateDistanceDict(dist_dict,start,nodes_checked,node,dist+1)
    else:
        # this means already checked all nodes from this run
        #print(f'All neighbouring nodes for current = {current.name} have been skipped')
        #print(f'Exiting from function call')
        #print('--------------------------------------------------------------------------')
        return


dist_dict_list = []

for valve_node in valve_node_network:
    new_dict = initializeDistances(valve_node_network)
    populateDistanceDict(new_dict,valve_node,[valve_node])
    dist_dict_list.append(new_dict)

    distance_dict = initializeDistances(valve_node_network)
    for key in distance_dict.keys():
        current_min_dist = float('inf')
        for dist_dict in dist_dict_list:
            if dist_dict[key]<current_min_dist:
                current_min_dist = dist_dict[key]
            else:
                continue
        distance_dict[key] = current_min_dist

        max_flow = 0


def calculatePotential(start_node, end_node, time_left,distance_dict):
    # returns how much the end node would contribute to the final flow sum
    distance = distance_dict[(start_node.name,end_node.name)]
    if time_left - distance - 1>0:
        return (time_left - distance - 1)*end_node.rate
    else:
        return 0

# def calculateUpperBoundFlow(current_nodes,nodes_left,time_left,distance_dict):
#     human_pos = current_nodes[0]
#     elephant_pos = current_nodes[1]
#     human_potentials = []
#     elephant_potentials = []
#     for node in nodes_left:
#         human_potentials.append(calculatePotential(human_pos, node, time_left,distance_dict))
#         elephant_potentials.append(calculatePotential(elephant_pos, node, time_left,distance_dict))
#     best_node_for_human = human_potentials[human_potentials.index(max(human_potentials))]
#     best_node_for_elephant = elephant_potentials[elephant_potentials.index(max(elephant_potentials))]



def ValveNodeTraversalWithHelp(curr_nodes,
                               dest_nodes,
                               distances_left,
                               time_left,
                               node_list,
                               curr_sum=0,
                               open_valve_sum = 0,
                               human_nodes=[],
                               elephant_nodes=[]
                              ):
    global max_flow

    #print(f'End of minute = {26-time_left}, human: {curr_nodes[0].name} -> {dest_nodes[0].name} (dist = {distances_left[0]}), elephant: {curr_nodes[1].name} -> {dest_nodes[1].name} (dist = {distances_left[1]})')
    #print(f'Nodes left = {node_list}, Human_nodes = {human_nodes}, Elephant_nodes = {elephant_nodes}')
    #print(f'Open valve sum = {open_valve_sum}, current sum = {curr_sum}\n')

    if time_left==0:
        #no more time left

        if curr_sum>max_flow:
            max_flow = curr_sum
            #print(f'found better pathing with pressure released = {curr_sum}')
            #print('Human Path: AA->'+'->'.join([node.name for node in human_nodes]))
            #print('Elephant Path: AA->'+'->'.join([node.name for node in elephant_nodes]))
        #print(f'Alg terminates with flow sum = {curr_sum}')
        #f.write(f'Alg terminates with flow sum = {curr_sum}\n')
        return

    if distances_left[0]==0 or distances_left[1]==0:
        # someone has reached their destination --> time to open a valve...

        if distances_left[0]==0 and distances_left[1]!=0:

            # Human arrived
            #print(f'Human arrives at: {dest_nodes[0].name}')
            # update position (human)
            curr_human_pos = dest_nodes[0]

            curr_sum += open_valve_sum
            time_left -= 1
            # open valves
            open_valve_sum += dest_nodes[0].rate
            new_human_nodes = human_nodes.copy()
            new_human_nodes.append(dest_nodes[0])
            new_elephant_nodes = elephant_nodes.copy()
            if len(node_list)>0:

                # # check if worth continuing here...
                # if len(node_list) == 1:
                #     last_node_potential = calculatePotential(curr_human_pos, node_list[0], time_left,distance_dict)
                #     leftover_elephant_potential = dest_nodes[1].rate*(time_left-distances_left[1]-1) if time_left-distances_left[1]-1>=0 else 0
                #     flow_from_valves_open = time_left*open_valve_sum
                #     if curr_sum+last_node_potential+leftover_elephant_potential+flow_from_valves_open<max_flow:
                #         #print('not worth visiting last node!')
                #         return

                for node in node_list:
                    person_travel_time = distance_dict[(curr_human_pos.name,node.name)]
                    new_human_dest = node
                    new_curr_tuple = (curr_human_pos,curr_nodes[1])
                    new_dest_tuple = (new_human_dest,dest_nodes[1])
                    new_distances_left = (person_travel_time,distances_left[1]-1)
                    updated_node_list = node_list.copy()
                    updated_node_list.remove(node)
                    ValveNodeTraversalWithHelp(new_curr_tuple,
                                               new_dest_tuple,
                                               new_distances_left,
                                               time_left,
                                               updated_node_list,
                                               curr_sum,
                                               open_valve_sum,
                                               new_human_nodes,
                                               new_elephant_nodes
                                              )
            else:
                ValveNodeTraversalWithHelp((curr_human_pos,curr_nodes[1]),
                                           (starting_node,dest_nodes[1]),
                                           (float('inf'),distances_left[1]-1),
                                           time_left,
                                           node_list,
                                           curr_sum,
                                           open_valve_sum,
                                           new_human_nodes,
                                           new_elephant_nodes
                                          )

        elif distances_left[0]!=0 and distances_left[1]==0:

            # Elephant arrived

            # update position (elephant)
            curr_elephant_pos = dest_nodes[1]

            curr_sum += open_valve_sum

            time_left -= 1
            # open valves
            open_valve_sum += dest_nodes[1].rate
            new_human_nodes = human_nodes.copy()
            new_elephant_nodes = elephant_nodes.copy()
            new_elephant_nodes.append(dest_nodes[1])
            if len(node_list)>0:

                # # check if worth continuing here...
                # if len(node_list) == 1:
                #     last_node_potential = calculatePotential(curr_elephant_pos, node_list[0], time_left,distance_dict)
                #     leftover_human_potential = dest_nodes[0].rate*(time_left-distances_left[0]-1) if time_left-distances_left[0]-1>=0 else 0
                #     flow_from_valves_open = time_left*open_valve_sum
                #     if curr_sum+last_node_potential+leftover_human_potential+flow_from_valves_open<max_flow:
                #         #print('not worth visiting last node!')
                #         return


                for node in node_list:
                    elephant_travel_time = distance_dict[(curr_elephant_pos.name,node.name)]
                    new_elephant_dest = node
                    new_curr_tuple = (curr_nodes[0],curr_elephant_pos)
                    new_dest_tuple = (dest_nodes[0],new_elephant_dest)
                    new_distances_left = (distances_left[0]-1,elephant_travel_time)
                    updated_node_list = node_list.copy()
                    updated_node_list.remove(node)
                    ValveNodeTraversalWithHelp(new_curr_tuple,
                                               new_dest_tuple,
                                               new_distances_left,
                                               time_left,
                                               updated_node_list,
                                               curr_sum,
                                               open_valve_sum,
                                               new_human_nodes,
                                               new_elephant_nodes
                                              )
            else:
                ValveNodeTraversalWithHelp((curr_nodes[0],curr_elephant_pos),
                                           (dest_nodes[0],starting_node),
                                           (distances_left[0]-1,float('inf')),
                                           time_left,
                                           node_list,
                                           curr_sum,
                                           open_valve_sum,
                                           new_human_nodes,
                                           new_elephant_nodes
                                          )
        else:

            # Both arrived



            # update position (human)
            curr_human_pos = dest_nodes[0]
            # update position (elephant)
            curr_elephant_pos = dest_nodes[1]
            #new_curr_tuple = (curr_human_pos,curr_elephant_pos)

            curr_sum += open_valve_sum

            time_left -= 1
            # open valves
            open_valve_sum += dest_nodes[0].rate + dest_nodes[1].rate
            new_human_nodes = human_nodes.copy()
            new_human_nodes.append(dest_nodes[0])
            new_elephant_nodes = elephant_nodes.copy()
            new_elephant_nodes.append(dest_nodes[1])
            #pick new destinations

            if len(node_list)==1:
                # only one possible destination to make sure to be fair and let elephant also
                # have a chance to be picked for this destination

                #check if worth continuing here...
                last_node_potential_elephant = calculatePotential(curr_elephant_pos, node_list[0], time_left,distance_dict)
                last_node_potential_human = calculatePotential(curr_human_pos, node_list[0], time_left,distance_dict)
                flow_from_valves_open = time_left*open_valve_sum
                if curr_sum+last_node_potential_elephant+flow_from_valves_open>max_flow:
                    #print('worth visiting last node with elephant!')
                    elephant_travel_time = distance_dict[(curr_elephant_pos.name,node_list[0].name)]
                    ValveNodeTraversalWithHelp((curr_human_pos,curr_elephant_pos),
                                               (starting_node,node_list[0]),
                                               (float('inf'),elephant_travel_time),
                                               time_left,
                                               [],
                                               curr_sum,
                                               open_valve_sum,
                                               new_human_nodes,
                                               new_elephant_nodes
                                              )
                elif curr_sum+last_node_potential_human+flow_from_valves_open>max_flow:
                    person_travel_time = distance_dict[(curr_human_pos.name,node_list[0].name)]
                    #print('worth visiting last node with human!')
                    ValveNodeTraversalWithHelp((curr_human_pos,curr_elephant_pos),
                                               (node_list[0],starting_node),
                                               [person_travel_time,float('inf')],
                                               time_left,
                                               [],
                                               curr_sum,
                                               open_valve_sum,
                                               new_human_nodes,
                                               new_elephant_nodes
                                              )
                else:
                    print('not worth visiting last node!')
                    return

                # elephant_travel_time = distance_dict[(curr_nodes[1].name,node_list[0].name)]
                # ValveNodeTraversalWithHelp((curr_human_pos,curr_elephant_pos),
                #                            (starting_node,node_list[0]),
                #                            (float('inf'),elephant_travel_time),
                #                            time_left,
                #                            [],
                #                            curr_sum,
                #                            open_valve_sum,
                #                            nodes_visited,
                #                            call_depth
                #                           )
                # person_travel_time = distance_dict[(curr_nodes[0].name,node_list[0].name)]
                # ValveNodeTraversalWithHelp((curr_human_pos,curr_elephant_pos),
                #                            (node_list[0],starting_node),
                #                            [person_travel_time,float('inf')],
                #                            time_left,
                #                            [],
                #                            curr_sum,
                #                            open_valve_sum,
                #                            nodes_visited,
                #                            call_depth
                #                           )

            else:
                # at least 2 nodes in node_list
                for first_node in node_list:
                    person_travel_time = distance_dict[(curr_human_pos.name,first_node.name)]
                    new_human_dest = first_node
                    updated_node_list = node_list.copy()
                    updated_node_list.remove(first_node)
                    for second_node in updated_node_list:
                        elephant_travel_time = distance_dict[(curr_elephant_pos.name,second_node.name)]
                        new_elephant_dest = second_node
                        new_updated_node_list = updated_node_list.copy()
                        new_updated_node_list.remove(second_node)
                        ValveNodeTraversalWithHelp((curr_human_pos,curr_elephant_pos),
                                                   (new_human_dest,new_elephant_dest),
                                                   (person_travel_time,elephant_travel_time),
                                                   time_left,
                                                   new_updated_node_list,
                                                   curr_sum,
                                                   open_valve_sum,
                                                   new_human_nodes,
                                                   new_elephant_nodes
                                                  )
    else:
        # both still travelling...

        min_dist = min(distances_left)
        if min_dist != float('inf'):
            curr_sum += open_valve_sum*min(min_dist,time_left)
            time_left = max(0,time_left-min_dist)
        else:
            curr_sum += open_valve_sum*time_left
            time_left = 0

        ValveNodeTraversalWithHelp(curr_nodes,
                                   dest_nodes,
                                   (distances_left[0]-min_dist,distances_left[1]-min_dist),
                                   time_left,
                                   node_list,
                                   curr_sum,
                                   open_valve_sum,
                                   human_nodes,
                                   elephant_nodes
                                  )


# 15 nodes worth visiting
best_starting_nodes = []
for node in nodes_worth_visiting:
#     print(f'Distance: {starting_node.name} -> {node.name} = {distance_dict[(starting_node.name,node.name)]}')
#     print(f'Flow values = {node.rate}')
    if calculatePotential(starting_node, node, 26,distance_dict)>300:
        best_starting_nodes.append(node)

for node in best_starting_nodes:
    print(f'Node = {node.name}, potential = {calculatePotential(starting_node, node, 26,distance_dict)}')

#print(distance_dict)
start = time.time()
for first_node in best_starting_nodes:
    updated_node_list = best_starting_nodes.copy()
    updated_node_list.remove(first_node)
    for second_node in updated_node_list:
        person_travel_time = distance_dict[(starting_node.name,first_node.name)]
        new_human_dest = first_node
        elephant_travel_time = distance_dict[(starting_node.name,second_node.name)]
        new_elephant_dest = second_node
        input_node_list = nodes_worth_visiting.copy()
        input_node_list.remove(first_node)
        input_node_list.remove(second_node)

        print('---------------- NEW CALL -------------------------------')
        print(f'Calling function with destinations: Human -> {new_human_dest.name} and Elephant -> {new_elephant_dest.name}')
        print('---------------- NEW CALL -------------------------------')
        #start = time.time()
        ValveNodeTraversalWithHelp((starting_node,starting_node),
                                   (new_human_dest,new_elephant_dest),
                                   (person_travel_time,elephant_travel_time),
                                   26,
                                   input_node_list)
        print(f'Current best = {max_flow}')
        #end = time.time()
        # print(f'TIME ELAPSED = {end-start} seconds\n\n\n')
end = time.time()
print(f'TIME ELAPSED = {end-start} seconds')

print(f'max flow = {max_flow}')
#f.write(f'max flow = {max_flow}')
f.close()
