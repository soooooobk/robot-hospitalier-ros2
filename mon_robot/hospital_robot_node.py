import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HospitalRobot(Node):
    def __init__(self):
        super().__init__('hospital_robot')
        
        self.speech_pub = self.create_publisher(
            String, '/robot_speech', 10)
        
        self.command_sub = self.create_subscription(
            String, '/robot_command',
            self.handle_command, 10)
        
        self.planning = {
            'Dr. Martin':  ['09h00 Patient A', '10h00 Patient B'],
            'Dr. Dupont':  ['09h30 Patient C', '11h00 Patient D'],
        }
        
        self.rooms = {
            'consultation': [5.0, 5.0],
            'urgences':     [-5.0, 5.0],
            'pharmacie':    [-5.0, -5.0],
            'accueil':      [0.0, 0.0],
        }
        
        self.get_logger().info('Robot Hospitalier démarré !')
        self.accueillir()

    def accueillir(self):
        msg = String()
        msg.data = "Bonjour ! Je suis votre assistant hospitalier. Comment puis-je vous aider ?"
        self.speech_pub.publish(msg)
        self.get_logger().info(msg.data)

    def handle_command(self, msg):
        commande = msg.data.lower()
        
        if 'guide' in commande:
            for room in self.rooms:
                if room in commande:
                    self.guider_patient(room)
                    return
        elif 'planning' in commande:
            for doctor in self.planning:
                if doctor.lower() in commande:
                    self.afficher_planning(doctor)
                    return
        elif 'appel' in commande:
            self.repondre_appel()
        else:
            self.accueillir()

    def guider_patient(self, destination):
        coords = self.rooms[destination]
        response = String()
        response.data = f"Je vous guide vers {destination}."
        self.speech_pub.publish(response)
        self.get_logger().info(
            f"Navigation vers {destination}: {coords}")

    def afficher_planning(self, doctor):
        rdvs = self.planning.get(doctor, [])
        response = String()
        response.data = f"Planning {doctor}: {', '.join(rdvs)}"
        self.speech_pub.publish(response)
        self.get_logger().info(response.data)

    def repondre_appel(self):
        response = String()
        response.data = "Appel reçu ! Un soignant arrive."
        self.speech_pub.publish(response)
        self.get_logger().info(response.data)

def main(args=None):
    rclpy.init(args=args)
    node = HospitalRobot()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()

